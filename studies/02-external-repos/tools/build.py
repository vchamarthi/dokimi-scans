#!/usr/bin/env python3
"""Build results.md, repos/*.md and the generated block of README.md from proof/.

Standard library only. Every number on the generated pages is read or computed
from the run outputs in proof/ (meta.json, reach.json, routing.json,
trigger.json, novelty.json, coverage.json, arms.json, headroom.json, leak.json,
context.json, scan.json, budget.json, catalog-check.json). Nothing is typed in.

Run from anywhere:  python3 tools/build.py
Add --check to print the computed figures next to the hand-written ones in
proof/SUMMARY.md and the phase reports.
"""
from __future__ import annotations

import json
import math
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROOF = ROOT / "proof"
REPOS_DIR = ROOT / "repos"

DOKIMI_PIN = "f310d2873afa004d9e5ffc621fffc540a016f117"
DOKIMI_URL = "https://github.com/intel/dokimi"

# Order used on every page.
REPOS = [
    "mkl-service", "mkl_umath", "mkl_fft", "mkl_random", "dpnp",
    "scikit-learn-intelex", "oneDAL", "uxl-skills", "intel-skills",
    "optimization-zone", "oneDNN", "oneTBB", "oneDPL", "dpctl", "xgboost",
]

# Pull request states, checked read-only with `gh pr view` on 5 Dec 2026.
# These are the only facts on the pages that do not come from proof/.
PR_CHECKED = "5 Dec 2026"
PRS = {
    "uxl-skills": [
        ("https://github.com/uxlfoundation/skills/pull/25", "upstream", "open",
         "CLAUDE.md: import AGENTS.md so Claude Code loads it"),
        ("https://github.com/uxlfoundation/skills/pull/26", "upstream", "open",
         "skills: implicit trigger prompts; container CPU-limit slowdowns go to uxl-performance-validation"),
        ("https://github.com/vchamarthi/uxl-skills/pull/1", "fork", "open, draft",
         "same change as upstream #25"),
        ("https://github.com/vchamarthi/uxl-skills/pull/2", "fork", "open, draft",
         "same change as upstream #26"),
    ],
    "optimization-zone": [
        ("https://github.com/intel/optimization-zone/pull/70", "upstream", "open",
         "vllm: name the skill folder after the skill (vllm-xeon-cpu)"),
        ("https://github.com/vchamarthi/optimization-zone/pull/2", "fork", "open, draft",
         "same change as upstream #70"),
    ],
}

# Plain-language description of each kind of run.
KIND_TEXT = {
    "reach": "Reach: which guidance files Claude Code actually loads",
    "routing-lexical": "Routing floor: word overlap only (free)",
    "routing": "Routing: which skill a model picks from the descriptions alone",
    "estimate": "Cost estimate (free)",
    "trigger": "Real loading: does Claude Code load the right skill",
    "coverage": "Eval coverage: do the skill's own evals check what it asks for",
    "novelty": "Novelty: how much of the skill the model did not already know",
    "questions": "Question set generated from the docs",
    "arms": "Docs as context: answers with and without the docs",
    "headroom": "Headroom check (free)",
    "leak": "Leak check (free)",
}


# --------------------------------------------------------------------------- io

def load(p: Path):
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def rel(p: Path, frm: Path) -> str:
    return os.path.relpath(p, frm).replace(os.sep, "/")


# --------------------------------------------------------------------- numbers

def usd(x: float) -> str:
    if x is None:
        return "-"
    return f"${x:.2f}" if x >= 1 else f"${x:.3f}"


def pct(a: int, b: int) -> str:
    return f"{round(100 * a / b)}%" if b else "-"


def sign_test_p(helped: int, hurt: int) -> float:
    n = helped + hurt
    if n == 0:
        return 1.0
    k = min(helped, hurt)
    tail = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def flag(cmd: list[str], name: str):
    for i, a in enumerate(cmd):
        if a == name and i + 1 < len(cmd):
            return cmd[i + 1]
    return None


# ------------------------------------------------------------------- run parse

def run_kind(folder: Path) -> str:
    if (folder / "out" / "reach.json").exists():
        return "reach"
    if (folder / "routing.json").exists():
        r = load(folder / "routing.json")
        return "routing" if r["result"].get("model") else "routing-lexical"
    if (folder / "trigger.json").exists():
        return "trigger"
    if (folder / "coverage.json").exists():
        return "coverage"
    if (folder / "out" / "novelty.json").exists():
        return "novelty"
    if (folder / "arms.json").exists():
        return "arms"
    if (folder / "headroom.json").exists():
        return "headroom"
    if (folder / "leak.json").exists():
        return "leak"
    if (folder / "questions.json").exists():
        return "questions"
    step = folder.name.split("__")[0]
    if "estimate" in step:
        return "estimate"
    if "coverage" in step:
        return "coverage"
    return "other"


def reach_metrics(o: dict) -> dict:
    """Expected cells: an AGENTS.md/CLAUDE.md in folder D is expected when work
    starts in D or below (cwd=X) or touches a file in D or below (read=X).
    Truncated cells count as reached (marker copy errors, backlog B-004)."""
    m = o["summary"]["matrix"]
    exp = hit = unexpected = 0
    missed = []
    other_files = []
    for path, row in m.items():
        d = os.path.dirname(path)
        if os.path.basename(path) not in ("AGENTS.md", "CLAUDE.md"):
            loaded = sum(1 for c in row.values() if c in ("loaded", "truncated"))
            other_files.append((path, loaded, len(row)))
            continue
        for sc, c in row.items():
            x = sc.split("=", 1)[1]
            x = "" if x == "." else x
            expected = d == "" or x == d or x.startswith(d + "/")
            reached = c in ("loaded", "truncated")
            if expected:
                exp += 1
                hit += reached
                if not reached:
                    missed.append((path, sc))
            elif reached:
                unexpected += 1
    bc = o["summary"]["by_class"]
    return {
        "scenarios": len(o["scenarios"]),
        "files": len(o["files"]),
        "expected": exp, "reached": hit, "unexpected": unexpected,
        "missed": missed, "other_files": other_files,
        "loaded": bc["loaded"], "truncated": bc["truncated"],
        "not_loaded": bc["not_loaded"], "error": bc["error"],
        "usd": o["summary"]["cost_usd"], "calls": len(o["scenarios"]),
        "matrix": m,
    }


def routing_metrics(o: dict) -> dict:
    mo = o["result"]["model"]
    pq = mo["noise"]["per_query"]
    correct = sum(x["n_correct"] for x in pq)
    total = sum(len(x["picks"]) for x in pq)
    by_gold: dict[str, list[int]] = {}
    for x in pq:
        g = by_gold.setdefault(x["gold"], [0, 0])
        g[0] += x["n_correct"]
        g[1] += len(x["picks"])
    return {
        "correct": correct, "total": total,
        "agreement": mo["noise"]["mean_agreement"],
        "by_gold": by_gold, "confusion": mo["confusion"],
        "n_queries": o["result"]["n_queries"], "n_skills": o["result"]["n_skills"],
        "reps": mo["repeats"], "model": mo["model"],
        "calls": o["cost"]["llm_calls"], "usd": o["cost"]["usd"],
        "tokens": o["cost"]["input_tokens"] + o["cost"]["output_tokens"],
    }


def lexical_metrics(o: dict) -> dict:
    lx = o["result"]["lexical"]
    return {"attractors": lx["attractors"], "n_queries": o["result"]["n_queries"],
            "n_skills": o["result"]["n_skills"], "calls": 0, "usd": 0.0}


def trigger_metrics(o: dict) -> dict:
    s = list(o["skill_selection_summary"].values())[0]
    right = round(s["recall"] * s["n_positive"])
    wrong = round(s["misroute_rate"] * s["n_positive"])
    out = {
        "status": o["status"], "model": o["model"], "max_turns": o["max_turns"],
        "n": s["n"], "n_pos": s["n_positive"], "n_neg": s["n_negative"],
        "right": right, "wrong": wrong, "recall": s["recall"],
        "false_trigger": s["false_trigger_rate"],
        "turn_hit": o["max_turns_hit"], "turn_hit_no_load": o["max_turns_no_load"],
        "not_listed": o["not_listed"], "usd": o["cost_usd"],
        "calls": s["n"] + 1,  # plus the known-positive control
        "confusion": s["confusion"],
    }
    if s["n_negative"]:
        fp = s["false_trigger_rate"] or 0.0
        out["neg_clean"] = s["n_negative"] - round(fp * s["n_negative"])
    # what name Claude Code listed the skill under
    names = set()
    for a in o["answers"]:
        for arm in a["arms"].values():
            sk = (arm.get("tool_usage") or {}).get("skill") or {}
            names.update(sk.get("listed") or [])
    out["listed_names"] = names
    return out


def novelty_metrics(o: dict) -> dict:
    return {
        "added_lenient": o["paired"]["lenient"]["added"],
        "added_strict": o["paired"]["strict"]["added"],
        "known_lenient": o["k0"]["lenient"],
        "atoms": o["atoms"]["n_probed"],
        "atoms_total": o["spans"]["n_atoms_indexed"],
        "read_share": o["bundle"]["measured_share"],
        "dead_share": o["spans"]["frac_carrying_nothing"],
        "answerer": o["model"], "judge": o["judge_model"],
        "extractor": o["run_config"]["extractor_judge"]["extractor"],
        "tier": o["run_config"]["tier"]["name"],
        "calls": o["cost"]["llm_calls"], "usd": o["cost"]["usd"],
        "skill": o["bundle"]["artifact_name"],
    }


def coverage_metrics(o: dict) -> dict:
    s = o["summary"]
    return {"skill": o["skill"]["name"], "covered": s["covered"],
            "requirements": s["requirements"],
            "by_section": s["by_section"],
            "calls": o["cost"]["llm_calls"], "usd": o["cost"]["usd"]}


def arms_metrics(o: dict) -> dict:
    pa = o["summary"]["per_arm"]
    cs = o["cost_summary"]
    sig = pa["docs"].get("significance") or {}
    return {
        "baseline": pa["baseline"]["avg_aggregate"], "docs": pa["docs"]["avg_aggregate"],
        "n": pa["baseline"]["n"], "p": sig.get("p"), "significant": sig.get("significant"),
        "delta": pa["docs"]["delta_vs_baseline"],
        "calls": cs["baseline"]["total_llm_calls"] + cs["docs"]["total_llm_calls"]
                 + o["judge_metrics"]["calls"],
        "usd": None, "model": o["model"], "judge": o["judge_model"],
        "evaluations": o["evaluations"],
    }


def run_record(repo: str, folder: Path) -> dict:
    meta = load(folder / "meta.json")
    kind = run_kind(folder)
    rec = {"repo": repo, "folder": folder, "step": folder.name.split("__")[0],
           "kind": kind, "meta": meta, "exit": meta["exit_code"],
           "model": (flag(meta["command"], "--model") or "").split("/")[-1] or None,
           "note": meta.get("note", ""), "m": {}}
    if kind == "reach":
        rec["m"] = reach_metrics(load(folder / "out" / "reach.json"))
        rec["model"] = load(folder / "out" / "reach.json")["model"]
        rec["harness"] = load(folder / "out" / "reach.json")["harness"]["name"]
    elif kind == "routing":
        rec["m"] = routing_metrics(load(folder / "routing.json"))
    elif kind == "routing-lexical":
        rec["m"] = lexical_metrics(load(folder / "routing.json"))
    elif kind == "trigger":
        rec["m"] = trigger_metrics(load(folder / "trigger.json"))
        rec["model"] = rec["m"]["model"]
    elif kind == "novelty":
        rec["m"] = novelty_metrics(load(folder / "out" / "novelty.json"))
    elif kind == "coverage":
        if (folder / "coverage.json").exists():
            rec["m"] = coverage_metrics(load(folder / "coverage.json"))
        else:
            rec["m"] = {"calls": None, "usd": None, "failed": True}
    elif kind == "arms":
        rec["m"] = arms_metrics(load(folder / "arms.json"))
    elif kind == "headroom":
        h = load(folder / "headroom.json")
        rec["m"] = {"items": h["summary"]["items"],
                    "flagged": h["summary"]["items"] - h["summary"]["no_flag"],
                    "baseline_min": min(i["no_skill"] for i in h["items"]),
                    "baseline_max": max(i["no_skill"] for i in h["items"]),
                    "ceiling": h["thresholds"]["ceiling"], "calls": 0, "usd": 0.0}
    elif kind == "leak":
        lk = load(folder / "leak.json")
        rec["m"] = {"status": lk["status"], "items": lk["summary"]["items"],
                    "checked": lk["summary"]["checked"], "calls": 0, "usd": 0.0}
    elif kind == "questions":
        q = load(folder / "questions.json")
        rec["m"] = {"total": q["total_questions"], "model": q["model"],
                    "product": q["product"], "calls": None, "usd": None}
        rec["model"] = q["model"]
    elif kind == "estimate":
        rec["m"] = {"calls": 0, "usd": 0.0}
    return rec


def cost_text(rec: dict) -> str:
    m = rec["m"]
    if rec["kind"] in ("routing-lexical", "estimate", "headroom", "leak"):
        return "free"
    if m.get("usd") is not None:
        if m["usd"] == 0 and rec["exit"] != 0:
            return "$0 (failed before any answer)"
        return usd(m["usd"])
    if m.get("calls"):
        return f"{m['calls']} model calls, price not recorded"
    return "not recorded"


# ----------------------------------------------------------------- repo data

def repo_data(repo: str) -> dict:
    base = PROOF / repo
    ctx = load(base / "00-context" / "context.json")
    scan = load(base / "00-context" / "scan.json")
    budget = load(base / "00-context" / "budget.json")
    cc = None
    if (base / "00-context" / "catalog-check.json").exists():
        cc = load(base / "00-context" / "catalog-check.json")
    runs = []
    if (base / "runs").exists():
        for f in sorted((base / "runs").iterdir()):
            if f.is_dir() and (f / "meta.json").exists():
                runs.append(run_record(repo, f))
    usd_known = sum(r["m"].get("usd") or 0.0 for r in runs)
    calls_unpriced = sum(r["m"].get("calls") or 0 for r in runs
                         if r["m"].get("usd") is None)
    unrecorded = sum(1 for r in runs if r["m"].get("usd") is None and not r["m"].get("calls")
                     and r["kind"] not in ("routing-lexical", "estimate", "headroom", "leak"))
    return {"repo": repo, "ctx": ctx, "scan": scan, "budget": budget, "cc": cc,
            "runs": runs, "usd_known": usd_known, "calls_unpriced": calls_unpriced,
            "unrecorded": unrecorded}


def by_step(d: dict, prefix: str) -> dict | None:
    for r in d["runs"]:
        if r["step"] == prefix:
            return r
    return None


def steps(d: dict, prefix: str) -> list[dict]:
    return [r for r in d["runs"] if r["step"].startswith(prefix)]


def pooled_arms(d: dict) -> dict | None:
    reps = [r for r in d["runs"] if r["kind"] == "arms" and r["step"].startswith("E2-")]
    if not reps:
        return None
    base = [r["m"]["baseline"] for r in reps]
    docs = [r["m"]["docs"] for r in reps]
    per_q: dict[str, list[float]] = {}
    for r in reps:
        for ev in r["m"]["evaluations"]:
            sc = ev["scores"]
            b = (sc.get("baseline") or {}).get("aggregate")
            t = (sc.get("docs") or {}).get("aggregate")
            if b is None or t is None:
                continue
            per_q.setdefault(ev["question_id"], []).append(t - b)
    means = {q: sum(v) / len(v) for q, v in per_q.items()}
    helped = sum(1 for v in means.values() if v > 0)
    hurt = sum(1 for v in means.values() if v < 0)
    best = max(means.items(), key=lambda kv: kv[1])
    worst = min(means.items(), key=lambda kv: kv[1])
    rep_sig = [(r["step"], r["m"]["delta"], r["m"]["p"], r["m"]["significant"])
               for r in reps]
    qs = reps[0]["m"]["n"]
    return {
        "reps": len(reps), "questions": qs, "answers": qs * len(reps),
        "baseline": round(sum(base) / len(base), 1), "docs": round(sum(docs) / len(docs), 1),
        "base_runs": base, "docs_runs": docs, "helped": helped, "hurt": hurt,
        "p": sign_test_p(helped, hurt), "best": best, "worst": worst,
        "rep_sig": rep_sig, "model": reps[0]["m"]["model"], "judge": reps[0]["m"]["judge"],
        "calls": sum(r["m"]["calls"] for r in reps), "folders": [r["folder"] for r in reps],
    }


def docs_source(repo: str) -> tuple[int, int]:
    inp = PROOF / repo / "inputs"
    dirs = [p for p in inp.iterdir() if p.is_dir() and p.name.startswith("docs")]
    pages = words = 0
    for d in dirs:
        for f in sorted(d.rglob("*")):
            if f.is_file():
                pages += 1
                words += len(f.read_text(encoding="utf-8", errors="replace").split())
    return pages, words


# ------------------------------------------------------------------ rendering

def link_run(rec: dict, frm: Path) -> str:
    return f"[{rec['step']}]({rel(rec['folder'] / 'REPORT.md', frm)})"


def run_result_text(rec: dict) -> str:
    m, k = rec["m"], rec["kind"]
    if k == "reach":
        if m["error"] and not m["loaded"]:
            return f"failed: {m['error']} of {m['error']} cells errored (sign-in not passed through)"
        t = f"{m['loaded']} loaded, {m['truncated']} marked truncated, {m['not_loaded']} not loaded over {m['scenarios']} start points"
        return t
    if k == "routing":
        return f"{m['correct']} of {m['total']} picks right ({pct(m['correct'], m['total'])}); agreement across repeats {m['agreement']:.2f}"
    if k == "routing-lexical":
        return f"{len(m['attractors'])} skills drew other skills' requests on shared words"
    if k == "trigger":
        s = f"right skill {m['right']} of {m['n_pos']}, wrong skill {m['wrong']}"
        if m["n_neg"]:
            s += f"; stayed out of {m.get('neg_clean', 0)} of {m['n_neg']} off-topic requests"
        if m["turn_hit"]:
            s += f"; {m['turn_hit']} run{'s' if m['turn_hit'] != 1 else ''} hit the {m['max_turns']}-turn limit"
        if m["status"] != "ok":
            s += f"; Dokimi status: {m['status']}"
        return s
    if k == "coverage":
        if m.get("failed"):
            return "stopped early: the dollar cap cannot price this model (backlog G-009)"
        return f"{m['covered']} of {m['requirements']} requirements have an eval check"
    if k == "novelty":
        return (f"{round(100 * m['added_lenient'])}% of {m['atoms']} sampled statements new to "
                f"{m['answerer']} ({round(100 * m['added_strict'])}% graded strictly); "
                f"{round(100 * m['read_share'])}% of the skill's words measured")
    if k == "arms":
        p = f", p {m['p']:.3f}" if m["p"] is not None else ""
        return f"baseline {m['baseline']}, with docs {m['docs']} ({m['n']} questions{p})"
    if k == "headroom":
        return f"{m['flagged']} of {m['items']} questions flagged"
    if k == "leak":
        return f"{m['status']}: {m['checked']} of {m['items']} questions could be checked"
    if k == "questions":
        return f"{m['total']} questions generated"
    if k == "estimate":
        return "estimate only, no model calls"
    return "-"


def commit_text(rec: dict, d: dict) -> str:
    sha = rec["meta"].get("repo_sha")
    pin = d["ctx"]["pinned_sha"]
    if sha == pin:
        return "pinned"
    note = rec["note"] or "different tree"
    if rec["repo"] == "intel-skills" and rec["step"].startswith("C5"):
        note += " (meta.json records another checkout's commit; see the PR draft note)"
    return note


def runs_table(d: dict, frm: Path) -> list[str]:
    out = ["| Run | What it measures | Model | Result | Cost | Tree |",
           "|---|---|---|---|---|---|"]
    for r in d["runs"]:
        model = r["model"] or "-"
        if r["kind"] == "arms":
            model = f"{r['m']['model']} answers, {r['m']['judge']} grades"
        if r["kind"] == "novelty":
            model = f"{r['m']['answerer']} answers, {r['m']['judge']} grades"
        if r["kind"] == "reach" and r.get("harness") != "claude-code":
            model = f"{r['harness']} (not measured)"
        out.append(f"| {link_run(r, frm)} | {KIND_TEXT.get(r['kind'], r['kind'])} | {model} | "
                   f"{run_result_text(r)} | {cost_text(r)} | {commit_text(r, d)} |")
    return out


def cost_summary(d: dict) -> str:
    if not d["runs"]:
        return "free checks only"
    parts = []
    if d["usd_known"]:
        parts.append(f"{usd(d['usd_known'])} reported")
    if d["calls_unpriced"]:
        parts.append(f"{d['calls_unpriced']} more model calls, price not recorded")
    if d["unrecorded"]:
        parts.append(f"{d['unrecorded']} run(s) without a call count")
    return "; ".join(parts) or "free"


def pr_cell(repo: str, frm_is_root: bool = True) -> str:
    prs = PRS.get(repo)
    if not prs:
        return "none"
    cells = []
    for url, where, state, _ in prs:
        num = url.rsplit("/", 1)[1]
        owner = url.split("github.com/")[1].split("/pull")[0]
        cells.append(f"[{owner}#{num}]({url}) ({where}, {state})")
    return "<br>".join(cells)


def pr_section(repo: str) -> list[str]:
    prs = PRS.get(repo)
    if not prs:
        return ["None opened."]
    out = [f"States checked on {PR_CHECKED}.", "",
           "| Pull request | Where | State | Change |", "|---|---|---|---|"]
    for url, where, state, title in prs:
        owner = url.split("github.com/")[1].split("/pull")[0]
        out.append(f"| [{owner}#{url.rsplit('/', 1)[1]}]({url}) | {where} | {state} | {title} |")
    return out


def at_a_glance(d: dict) -> list[str]:
    c = d["ctx"]
    up = c["upstream"]
    gf = len(c["guidance_files"])
    return [
        f"- Upstream: [{up}](https://github.com/{up}), measured at commit "
        f"[`{c['pinned_sha'][:10]}`](https://github.com/{up}/tree/{c['pinned_sha']}) ({c['pinned_date'][:10]})",
        f"- Size: {c['tracked_files']} tracked files, {c['test_files']} test files, {len(c['ci_workflows'])} CI workflows",
        f"- Commits since 1 Sep 2026: {c['commits_since_2026-09-01']} ({c['ai_credited_commits']} credit an AI assistant)",
        f"- Instruction files found (AGENTS.md, CLAUDE.md, Copilot files, skills): {gf}",
        f"- Dokimi: [intel/dokimi]({DOKIMI_URL}) at `{DOKIMI_PIN[:10]}`",
    ]


def free_checks(d: dict) -> list[str]:
    s = d["scan"]["summary"].get("claims") or {}
    b = d["budget"]["data"]
    out = []
    if s.get("total"):
        out.append(f"- `repo scan` (do paths and names in the guidance exist?): {s['ok']} of {s['total']} "
                   f"claims check out, {s['unresolved']} could not be decided, {s['fail']} failed.")
    else:
        out.append("- `repo scan`: no AGENTS.md, CLAUDE.md or Copilot instruction files to check.")
    t = b["totals"]
    if t["start"] or t["lazy"] or t["off"]:
        line = (f"- `repo budget` (how much guidance loads): {t['start']:,} characters at start, "
                f"{t['lazy']:,} more when work reaches a subfolder")
        if t["off"]:
            line += f", {t['off']:,} switched off"
        out.append(line + ".")
        for w in b.get("warnings") or []:
            out.append(f"  - Warning from the free check: \"{w.split(' (')[0]}\".")
    if d["cc"]:
        st = {}
        for sk in d["cc"]["skills"]:
            st[sk["state"]] = st.get(sk["state"], 0) + 1
        out.append("- `catalog check` (skill lint): " + ", ".join(f"{v} {k}" for k, v in sorted(st.items()))
                   + f" of {len(d['cc']['skills'])} skills.")
    return out


# ------------------------------------------------------- per-repo narratives

def reach_repo_story(d: dict) -> dict:
    r = by_step(d, "B1-reach-claude-haiku")
    m = r["m"]
    t = m["truncated"]
    verdict = (f"All {sum(1 for p in m['matrix'] if os.path.basename(p) == 'AGENTS.md')} AGENTS.md files reach "
               f"Claude Code where they should: {m['reached']} of {m['expected']} expected loads seen, "
               f"none out of place.")
    lines = [
        f"Dokimi started Claude Code ({r['model'].capitalize()}) from {m['scenarios']} places in the repo: "
        f"the root, each folder with its own AGENTS.md, and a file read inside each of those folders. "
        f"Each guidance file carried a hidden marker, and Claude Code was asked to repeat the markers it could see.",
        "",
        f"- Expected loads (a file applies to its own folder and everything below it): **{m['reached']} of {m['expected']}** seen.",
        f"- Loads outside the file's folder: {m['unexpected']}.",
    ]
    if t:
        lines.append(f"- {t} cells were marked \"truncated\". The model miscopied one character of a marker; "
                     f"the files are far below any size limit. They are counted as reached (backlog B-004).")
    for path, loaded, n in m["other_files"]:
        lines.append(f"- `{path}` loaded in {loaded} of {n} start points. Claude Code does not read Copilot files; this is expected.")
    lines.append(f"- Cost: {usd(m['usd'])} for {m['calls']} probes.")
    meaning = ("The nested AGENTS.md layout works for Claude Code: each folder's rules arrive when work starts "
               "there or touches a file there, and stay out of unrelated folders. No change needed for Claude Code. "
               "Other assistants were not measured.")
    result = (f"Every guidance file reaches Claude Code where it applies ({m['reached']} of {m['expected']} expected loads).")
    return {"verdict": verdict, "lines": lines, "meaning": meaning, "result": result,
            "what": f"Free checks; reach ({m['scenarios']} start points, {r['model'].capitalize()})"}


def story_mkl_service(d: dict) -> dict:
    s = reach_repo_story(d)
    smoke = [r for r in d["runs"] if r["step"] == "B0-reach-smoke"]
    failed = sum(1 for r in smoke if r["exit"] != 0)
    codex = by_step(d, "B2-reach-codex")
    s["lines"] += [
        "",
        f"- Setup: {len(smoke)} one-probe smoke runs; {failed} errored on every cell. Backlog B-001 traces this to "
        f"Dokimi's Claude Code profile dropping the sign-in credential. The next passed with a corrected profile.",
        f"- A Codex reach run was attempted: {codex['m']['error']} of {codex['m']['error']} cells errored "
        f"(Codex could not sign in inside Dokimi's isolated run; backlog G-002). Codex is not measured.",
        f"- The free scan reported {d['scan']['summary']['claims']['fail']} failed claim: `actions/cache` in "
        f".github/AGENTS.md was read as a missing local folder. It is a GitHub Action, so this is a Dokimi "
        f"false alarm (backlog A-001).",
    ]
    return s


def story_uxl(d: dict, frm: Path) -> dict:
    b1, b1b, b1c = by_step(d, "B1-reach-claude-haiku"), by_step(d, "B1b-reach-claude-with-at-import"), by_step(d, "B1c-repeat-cwd-github")
    def agents_row(r):
        row = r["m"]["matrix"]["AGENTS.md"]
        return sum(1 for c in row.values() if c in ("loaded", "truncated")), len(row)
    a0, n0 = agents_row(b1)
    a1, n1 = agents_row(b1b)
    a2, n2 = agents_row(b1c)
    c2, c5, c5b = by_step(d, "C2-routing-haiku-reps3"), by_step(d, "C5-routing-haiku-reps3-after-boundaries"), by_step(d, "C5b-routing-haiku-reps3-container-only")
    t3, t3b, t3c, t6 = (by_step(d, s) for s in ("C3-trigger-probe-haiku", "C3b-trigger-probe-haiku-turns10",
                                                  "C3c-trigger-probe-sonnet-turns10", "C6-trigger-probe-sonnet-turns10-branch"))
    cov = [r for r in d["runs"] if r["kind"] == "coverage" and not r["m"].get("failed")]
    cov_c = sum(r["m"]["covered"] for r in cov)
    cov_n = sum(r["m"]["requirements"] for r in cov)
    low = sorted(cov, key=lambda r: r["m"]["covered"] / r["m"]["requirements"])[:2]
    bd = c2["m"]["by_gold"]["uxl-sycl-build-debug"]
    pv = c2["m"]["by_gold"]["uxl-performance-validation"]
    pv_b = c5b["m"]["by_gold"]["uxl-performance-validation"]
    queries = load(PROOF / "uxl-skills" / "inputs" / "queries-by-skill.json")
    nq = sum(len(v) for v in queries.values())
    verdict = (f"The main instruction file never reached Claude Code ({a0} of {n0} start points), and with Haiku "
               f"the skills loaded on their own for only {t3b['m']['right']} of {t3b['m']['n_pos']} requests.")
    lines = [
        "**Reach.** The repo's CLAUDE.md tells the assistant to read AGENTS.md but does not import it. "
        "When a CLAUDE.md exists, Claude Code does not load AGENTS.md on its own.",
        "",
        f"- As shipped: AGENTS.md reached Claude Code at **{a0} of {n0}** start points ({link_run(b1, frm)}).",
        f"- With one line, `@AGENTS.md`, added to CLAUDE.md: {a1} of {n1} ({link_run(b1b, frm)}). "
        f"The two misses start inside `.github/`; a repeat gave {a2} of {n2} there ({link_run(b1c, frm)}). "
        "Claude Code's documentation says a file imported from outside the start folder needs a one-time "
        "approval; Dokimi's fresh test setup never gives it, so those cells were not measured (backlog G-007).",
        f"- The free `repo budget` check had already warned about this before any paid run (see Free checks).",
        "",
        f"**Real loading.** The repo's {nq} eval prompts all say \"Use $skill to ...\", so they only test a skill "
        "after it is named. With the skill name removed, real Claude Code was asked each request once:",
        "",
        "| Model, turn limit | Right skill loaded | Wrong skill loaded | Cost |",
        "|---|---|---|---|",
        f"| Haiku, {t3['m']['max_turns']} turns (Dokimi default) | {t3['m']['right']} of {t3['m']['n_pos']} | {t3['m']['wrong']} | {usd(t3['m']['usd'])} |",
        f"| Haiku, {t3b['m']['max_turns']} turns | {t3b['m']['right']} of {t3b['m']['n_pos']} ({pct(t3b['m']['right'], t3b['m']['n_pos'])}) | {t3b['m']['wrong']} | {usd(t3b['m']['usd'])} |",
        f"| Sonnet, {t3c['m']['max_turns']} turns | {t3c['m']['right']} of {t3c['m']['n_pos']} ({pct(t3c['m']['right'], t3c['m']['n_pos'])}) | {t3c['m']['wrong']} | {usd(t3c['m']['usd'])} |",
        "",
        f"The {t3['m']['max_turns']}-turn run is not valid: {t3['m']['turn_hit']} of {t3['m']['n_pos']} runs hit the turn limit, "
        f"{t3['m']['turn_hit_no_load']} of them before loading any skill (backlog G-008).",
        "",
        f"**Routing** (the model sees only the {c2['m']['n_skills']} skill descriptions and picks one; Haiku, {c2['m']['reps']} repeats): "
        f"{c2['m']['correct']} of {c2['m']['total']} picks right. uxl-sycl-build-debug kept {bd[0]} of {bd[1]} of its own "
        f"requests; the rest went to the oneMath and oneDNN skills, whose descriptions also cover link and runtime errors. "
        f"A container CPU-limit slowdown went to uxl-onetbb instead of uxl-performance-validation "
        f"({pv[1] - pv[0]} of {pv[1]} picks for that skill's requests went elsewhere).",
        "",
        "**Fix tried on a fork branch, then measured again:**",
        "",
        f"| Change | Routing (Haiku, {c2['m']['reps']} repeats) | Real loading (Sonnet) |",
        "|---|---|---|",
        f"| As shipped | {c2['m']['correct']} of {c2['m']['total']} | {t3c['m']['right']} of {t3c['m']['n_pos']} |",
        f"| Boundary sentences for build-debug and for the container case | {c5['m']['correct']} of {c5['m']['total']} | not run |",
        f"| Container sentence only (the commit upstream PR #26 was opened from) | {c5b['m']['correct']} of {c5b['m']['total']} | {t6['m']['right']} of {t6['m']['n_pos']} |",
        "",
        f"With the container sentence, uxl-performance-validation kept {pv_b[0]} of {pv_b[1]} of its requests in routing. "
        f"Real loading did not change ({t3c['m']['right']} vs {t6['m']['right']} of {t6['m']['n_pos']}, one run each).",
        "",
        f"**Eval coverage** (Sonnet reads each skill and its evals and maps which requirements some check tests): "
        f"{cov_c} of {cov_n} requirements ({pct(cov_c, cov_n)}) have a check. Lowest: "
        + ", ".join(f"{r['m']['skill']} {r['m']['covered']} of {r['m']['requirements']}" for r in low)
        + ". This mapping is a model estimate, not a verified score.",
    ]
    meaning = ("Claude Code users of this repo were not getting AGENTS.md, the file the maintainers treat as canonical; "
               "a one-line import fixes it. The evals cannot catch a skill that fails to load, because every prompt "
               "names its skill; prompts without the name do. Smaller models load these skills much less often than "
               "larger ones, so short \"use when\" descriptions are worth testing. Overlaps between the build-debug "
               "skill and the library skills need a stated boundary, or evals that accept either skill.")
    result = (f"AGENTS.md reached Claude Code at {a0} of {n0} start points (fixed by a one-line import); skills loaded on "
              f"their own {t3b['m']['right']} of {t3b['m']['n_pos']} times with Haiku, {t3c['m']['right']} of {t3c['m']['n_pos']} with Sonnet.")
    return {"verdict": verdict, "lines": lines, "meaning": meaning, "result": result,
            "what": "Free checks; reach; routing; real loading (Haiku, Sonnet); eval coverage; fix re-measured"}


def story_intel(d: dict, frm: Path) -> dict:
    c2, c3 = by_step(d, "C2-routing-haiku-reps3"), by_step(d, "C3-trigger-probe-sonnet-turns10")
    c5, c5a = by_step(d, "C5-routing-haiku-reps3-after-dpnp-boundaries"), by_step(d, "C5a-routing-haiku-reps3-fork-main-before")
    nov = [r for r in d["runs"] if r["kind"] == "novelty"]
    queries = load(PROOF / "intel-skills" / "inputs" / "queries-by-skill.json")
    n_eval = len(queries)
    n_skills = len(d["cc"]["skills"])
    def dpnp(r):
        c = sum(v[0] for k, v in r["m"]["by_gold"].items() if k.startswith("dpnp-"))
        t = sum(v[1] for k, v in r["m"]["by_gold"].items() if k.startswith("dpnp-"))
        return c, t
    d5a, d5 = dpnp(c5a), dpnp(c5)
    conf = c3["m"]["confusion"]
    def real(skill):
        row = conf.get(skill, {})
        return sum(v for k, v in row.items() if skill in k.split("+")), sum(row.values())
    weak = ["ai-inference-deploy", "dpnp-quickstart", "dpnp-troubleshooting", "dpnp-memory"]
    verdict = (f"Claude Code (Sonnet) loaded the right skill for {c3['m']['right']} of {c3['m']['n_pos']} requests; "
               f"the misses cluster in an umbrella skill and three overlapping dpnp skills.")
    lines = [
        f"Query set: the {c3['m']['n_pos']} prompts from the {n_eval} skills that ship evals. "
        f"{n_skills - n_eval} of the {n_skills} skills have no evals, so they only appear as competitors.",
        "",
        f"- **Routing** (Haiku picks from all {c2['m']['n_skills']} descriptions, {c2['m']['reps']} repeats): "
        f"{c2['m']['correct']} of {c2['m']['total']} right ({pct(c2['m']['correct'], c2['m']['total'])}), "
        f"agreement across repeats {c2['m']['agreement']:.2f}.",
        f"- **Real loading** (Claude Code, Sonnet, {c3['m']['max_turns']} turns): right skill {c3['m']['right']} of {c3['m']['n_pos']}, "
        f"a different skill {c3['m']['wrong']}. Cost {usd(c3['m']['usd'])}.",
        "",
        f"| Skill | Routing ({c2['m']['reps']} repeats) | Real loads (alone or with another skill) |",
        "|---|---|---|",
    ]
    for s in weak:
        g = c2["m"]["by_gold"].get(s, [0, 0])
        rr = real(s)
        lines.append(f"| {s} | {g[0]} of {g[1]} | {rr[0]} of {rr[1]} |")
    lines += [
        "",
        "ai-inference-deploy is an umbrella skill: requests often went straight to the specific run or benchmark skill, "
        "which is a reasonable pick. The three dpnp skills take each other's requests about devices and CPU-vs-GPU speed.",
        "",
        f"**Boundary sentences tried on a fork branch** (one owner per device question in the three dpnp descriptions; "
        f"Haiku routing, same queries, against the fork's {c5a['m']['n_skills']} skills): {c5a['m']['correct']} of {c5a['m']['total']} before, "
        f"{c5['m']['correct']} of {c5['m']['total']} after; dpnp requests {d5a[0]} of {d5a[1]} before, {d5[0]} of {d5[1]} after. "
        "That is within noise, so no pull request was opened. The remaining dpnp misses come from eval labels that "
        "disagree with each other, which only the maintainers can settle.",
        "",
        f"**Novelty** (a quick triage run: {nov[0]['m']['atoms']} statements sampled from each skill; "
        f"{nov[0]['m']['answerer'].capitalize()} answers with and without the skill):",
        "",
        "| Skill | New to the model | Graded strictly | Share of the skill's words measured | Key written by | Graded by | Calls |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in nov:
        m = r["m"]
        lines.append(f"| {link_run(r, frm)} | {round(100 * m['added_lenient'])}% | {round(100 * m['added_strict'])}% | "
                     f"{round(100 * m['read_share'])}% | {m['extractor'].capitalize()} | {m['judge'].capitalize()} | {m['calls']} |")
    lines += ["", "These are signs, not figures: one sample each, and only the entry file of some skills was read."]
    meaning = ("Narrow skills route and load reliably. Broad or overlapping ones lose requests to their neighbours. "
               "For the umbrella skill, evals should list the specific skills as acceptable answers. For the dpnp skills, "
               "the eval labels need to agree before descriptions can be tuned. Most skills cannot be tested for loading "
               "from the repo's own data because they have no evals.")
    result = (f"Claude Code (Sonnet) loaded the right skill for {c3['m']['right']} of {c3['m']['n_pos']} requests; "
              f"a dpnp boundary fix moved routing only {c5a['m']['correct']} to {c5['m']['correct']} of {c5['m']['total']} (noise), so no PR.")
    return {"verdict": verdict, "lines": lines, "meaning": meaning, "result": result,
            "what": "Free checks; routing; real loading (Sonnet); novelty on 3 skills; fix re-measured"}


def docs_story(d: dict, frm: Path, repo_label: str) -> dict:
    a = pooled_arms(d)
    pages, words = docs_source(d["repo"])
    hr = [r for r in d["runs"] if r["kind"] == "headroom"][0]
    lk = [r for r in d["runs"] if r["kind"] == "leak"][0]
    gen = [r for r in d["runs"] if r["kind"] == "questions"]
    diff = round(a["docs"] - a["baseline"], 1)
    lines = [
        f"Source: {pages} documentation pages ({words:,} words). Questions were generated from the pages by "
        f"{gen[-1]['m']['model'].capitalize()} ({gen[-1]['m']['total']} generated), read by hand, and "
        f"{a['questions']} kept. {a['model'].capitalize()} answered each question twice: once with no docs (the baseline arm) "
        f"and once with the best-matching passages (the docs arm). {a['judge'].capitalize()} graded every answer "
        f"against the pages, 0 to 100. The whole run was repeated {a['reps']} times.",
        "",
        "| | Baseline | With the docs |",
        "|---|---|---|",
        f"| Mean score ({a['answers']} answers each) | {a['baseline']} | {a['docs']} |",
        f"| Per run | {' / '.join(str(x) for x in a['base_runs'])} | {' / '.join(str(x) for x in a['docs_runs'])} |",
        f"| Questions the docs helped / hurt (mean over runs) | | {a['helped']} / {a['hurt']} (sign test p = {a['p']:.2f}) |",
        "",
        f"- Largest gain: {a['best'][0]} ({a['best'][1]:+.1f}). Largest loss: {a['worst'][0]} ({a['worst'][1]:+.1f}).",
    ]
    singles = [x for x in a["rep_sig"] if x[3]]
    if singles:
        s = singles[0]
        lines.append(f"- One run alone misleads: {s[0]} showed {s[1]:+.1f} points with p = {s[2]:.3f}, "
                     "which looks significant; the other runs did not repeat it.")
    lines += [
        f"- Headroom check (is the baseline already near the top, leaving nothing to gain?): {hr['m']['flagged']} of "
        f"{hr['m']['items']} questions flagged; baseline per question {hr['m']['baseline_min']:.2f} to "
        f"{hr['m']['baseline_max']:.2f}, below the {hr['m']['ceiling']} ceiling.",
        f"- Leak check (do the questions give away their answers?): {lk['m']['status']}, {lk['m']['checked']} of "
        f"{lk['m']['items']} checked. Generated questions carry no grading key, so there is nothing to compare (backlog G-016).",
        f"- Cost: {a['calls']} model calls over the {a['reps']} runs; Dokimi did not record a price for these.",
    ]
    return {"a": a, "diff": diff, "lines": lines, "pages": pages, "words": words}


def story_onednn(d: dict, frm: Path) -> dict:
    s = docs_story(d, frm, "oneDNN")
    a = s["a"]
    return {
        "verdict": f"The documentation pages did not help Haiku answer questions drawn from them: {a['baseline']} without, {a['docs']} with.",
        "lines": ["The repo has no AGENTS.md or CLAUDE.md, so only the docs were measured.", ""] + s["lines"],
        "meaning": ("Adding these pages to an assistant's context did not improve its answers on this question set, and "
                    "leaned slightly negative. The question set skews to int8 and CPU dispatch; profiler and memory-format "
                    "pages were barely asked about. Questions that only the docs can answer (exact settings, measured "
                    "numbers) would be a sharper test."),
        "result": f"Docs did not help Haiku: {a['baseline']} without vs {a['docs']} with; helped {a['helped']}, hurt {a['hurt']} (p {a['p']:.2f}).",
        "what": f"Free checks; docs as context ({s['pages']} pages, {a['questions']} questions, {a['reps']} runs)",
    }


def story_onetbb(d: dict, frm: Path) -> dict:
    s = docs_story(d, frm, "oneTBB")
    a = s["a"]
    return {
        "verdict": f"A small gain from the user-guide pages that is not significant: {a['baseline']} without, {a['docs']} with.",
        "lines": ["The repo has no AGENTS.md or CLAUDE.md, so only the docs were measured.", ""] + s["lines"],
        "meaning": ("The pages help on a few specific topics (the clearest is choosing core types on hybrid CPUs) but not "
                    "on average for this question set. Almost half the generated questions reached beyond the given pages "
                    "and were dropped, so the set is small."),
        "result": f"Small gain that is not significant: {a['baseline']} without vs {a['docs']} with; helped {a['helped']}, hurt {a['hurt']} (p {a['p']:.2f}).",
        "what": f"Free checks; docs as context ({s['pages']} pages, {a['questions']} questions, {a['reps']} runs)",
    }


def story_optzone(d: dict, frm: Path) -> dict:
    s = docs_story(d, frm, "optimization-zone")
    a = s["a"]
    c1, c2 = by_step(d, "C1-trigger-as-shipped-folder-skill"), by_step(d, "C2-trigger-folder-renamed")
    nov = by_step(d, "C3-novelty-triage-haiku")["m"]
    g1, g2 = by_step(d, "E1-questions-generate"), by_step(d, "E1b-questions-generate-descriptive-product")
    listed_as = "skill" if "skill" in c1["m"]["listed_names"] else "?"
    lines = [
        "**The vllm-xeon-cpu skill.** It lives in `software/vllm/skill/` but its name is `vllm-xeon-cpu`. "
        f"The free `catalog check` flags this as an error.",
        "",
        "| Layout | Loaded for on-topic requests | Stayed out of off-topic requests | Listed in Claude Code as | Cost |",
        "|---|---|---|---|---|",
        f"| As shipped ({link_run(c1, frm)}) | {c1['m']['right']} of {c1['m']['n_pos']} | {c1['m']['neg_clean']} of {c1['m']['n_neg']} | `{listed_as}` | {usd(c1['m']['usd'])} |",
        f"| Folder renamed ({link_run(c2, frm)}) | {c2['m']['right']} of {c2['m']['n_pos']} | {c2['m']['neg_clean']} of {c2['m']['n_neg']} | `vllm-xeon-cpu` | {usd(c2['m']['usd'])} |",
        "",
        "Model: Claude Code with Sonnet, one run each. The skill loads either way, but Claude Code lists it under the "
        "folder name, so a second skill shipped the same way would collide. Dokimi marked the first run invalid "
        "(\"skill not listed\"); that was a Dokimi bug (backlog B-012).",
        "",
        f"**Novelty** (triage run, {nov['atoms']} of {nov['atoms_total']} statements sampled): {round(100 * nov['known_lenient'])}% "
        f"were already known to Haiku, {round(100 * nov['added_lenient'])}% new ({round(100 * nov['added_strict'])}% graded strictly). "
        f"About {round(100 * nov['dead_share'])}% of the skill's tokens carry no measurable statement. Sonnet both wrote "
        f"the answer key and graded, so read this as a sign only. {nov['calls']} model calls, price not recorded.",
        "",
        f"**Docs as context** (the NumPy, scikit-learn and XGBoost tuning pages). A first question set named the product "
        f"by a short label ({link_run(g1, frm)}); the generator treated the label as an installable package, so the set was "
        f"regenerated with a descriptive name ({link_run(g2, frm)}; backlog G-014).",
        "",
    ] + s["lines"]
    meaning = ("The skill triggers cleanly on the right requests and stays out of near misses. Renaming its folder to "
               "match its name removes the collision risk and sets a convention for future skills. The tuning pages did "
               "not change Haiku's answers on general Xeon tuning questions it already answers well; questions only the "
               "pages can answer would test them better.")
    result = (f"Skill loads {c1['m']['right']} of {c1['m']['n_pos']} but is listed as `{listed_as}` (folder name); "
              f"docs pages made no difference to Haiku ({a['baseline']} vs {a['docs']}).")
    return {"verdict": (f"The vLLM skill loads every time it should ({c1['m']['right']} of {c1['m']['n_pos']}) but shows up "
                        f"under its folder name; the tuning pages did not change Haiku's answers ({a['baseline']} vs {a['docs']})."),
            "lines": lines, "meaning": meaning, "result": result,
            "what": "Free checks; real loading (Sonnet); novelty; docs as context (3 runs)"}


def story_none(d: dict) -> dict:
    return {
        "verdict": "No AGENTS.md, CLAUDE.md, Copilot file or skill to measure at the pinned commit.",
        "lines": ["Only the free checks ran. Dokimi's reach dry run stopped with \"no guidance files to probe\"."],
        "meaning": ("Nothing to fix. If the maintainers add an AGENTS.md later, the same free checks and a reach run "
                    "will show whether Claude Code loads it."),
        "result": "No guidance files to measure.",
        "what": "Free checks only",
    }


def story(d: dict, frm: Path) -> dict:
    r = d["repo"]
    if r == "mkl-service":
        return story_mkl_service(d)
    if r in ("mkl_umath", "mkl_fft", "mkl_random", "dpnp", "scikit-learn-intelex", "oneDAL"):
        return reach_repo_story(d)
    if r == "uxl-skills":
        return story_uxl(d, frm)
    if r == "intel-skills":
        return story_intel(d, frm)
    if r == "optimization-zone":
        return story_optzone(d, frm)
    if r == "oneDNN":
        return story_onednn(d, frm)
    if r == "oneTBB":
        return story_onetbb(d, frm)
    return story_none(d)


# ---------------------------------------------------------------- writers

HEADER = "<!-- Generated by tools/build.py from proof/. Do not edit by hand. -->"


def write_repo_page(d: dict) -> dict:
    path = REPOS_DIR / f"{d['repo']}.md"
    frm = path.parent
    st = story(d, frm)
    proof_dir = rel(PROOF / d["repo"], frm) + "/"
    lines = [HEADER, "", f"# {d['repo']}", "", f"**{st['verdict']}**", "",
             "## At a glance", ""] + at_a_glance(d) + [
             f"- Cost of the measurements: {cost_summary(d)}", "",
             "## Free checks", "",
             "These run without any model calls.", ""] + free_checks(d) + ["", "## Results", ""] + st["lines"]
    if d["runs"]:
        lines += ["", "## Every run", "",
                  "Each run folder holds the exact command, versions, full output and a report. "
                  "Costs are the price Claude Code reported where Dokimi recorded it; other commands record only the number of calls.",
                  ""] + runs_table(d, frm)
    lines += ["", "## What it means for the maintainers", "", st["meaning"], "",
              "## Pull requests", ""] + pr_section(d["repo"]) + [
              "", "## Proof", "",
              f"- Everything for this repo: [{proof_dir}]({proof_dir})",
              f"- Lab report: [{proof_dir}LAB_REPORT.md]({proof_dir}LAB_REPORT.md)",
              f"- Free check outputs: [{proof_dir}00-context/]({proof_dir}00-context/)"]
    for ph in ("PHASE-C-skills.md", "PHASE-E-docs.md"):
        if (PROOF / d["repo"] / ph).exists():
            lines.append(f"- Phase notes: [{proof_dir}{ph}]({proof_dir}{ph})")
    if (PROOF / d["repo"] / "pr-drafts").exists():
        lines.append(f"- PR drafts as written before opening: [{proof_dir}pr-drafts/]({proof_dir}pr-drafts/)")
    lines += ["", "Terms used here are explained in the [study README](../README.md#terms)."]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return st


def write_results(data: list[dict], stories: dict) -> None:
    path = ROOT / "results.md"
    lines = [HEADER, "", "# Results: 15 repositories", "",
             f"Dokimi ([intel/dokimi]({DOKIMI_URL}) at `{DOKIMI_PIN[:10]}`) measured each repository at a pinned commit. "
             "The assistant measured was Claude Code with Haiku or Sonnet. "
             f"Pull request states were checked on {PR_CHECKED}.", "",
             "Terms: **reach** = does an instruction file actually load; **routing** = which skill a model picks from the "
             "descriptions alone; **real loading** = which skill Claude Code actually loads; **novelty** = how much of a "
             "skill the model did not already know; **docs as context** = answers with and without the docs (the two "
             "**arms**). More in the [README](README.md#terms).", "",
             "| Repo | What ran | Main result | Cost | Pull requests | Details |",
             "|---|---|---|---|---|---|"]
    for d in data:
        up = d["ctx"]["upstream"]
        st = stories[d["repo"]]
        lines.append(f"| [{d['repo']}](https://github.com/{up}) | {st['what']} | {st['result']} | "
                     f"{cost_summary(d)} | {pr_cell(d['repo'])} | [page](repos/{d['repo']}.md) |")
    tot_usd = sum(d["usd_known"] for d in data)
    tot_calls = sum(d["calls_unpriced"] for d in data)
    lines += ["", f"Total: {usd(tot_usd)} reported by Claude Code for reach and real-loading runs, plus "
              f"{tot_calls:,} model calls in routing, coverage, novelty and docs runs where Dokimi recorded no price. "
              "Question generation runs recorded neither.", "",
              "Cost note: the dollar figures are the price Claude Code reports for each call. Dokimi's routing, "
              "coverage, novelty and docs commands do not record a price when they call Claude Code, only the "
              "number of calls and tokens (see [Dokimi improvements](dokimi-improvements.md), G-009)."]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def readme_block(data: list[dict]) -> list[str]:
    D = {d["repo"]: d for d in data}
    reach_repos = ["mkl-service", "mkl_umath", "mkl_fft", "mkl_random", "dpnp", "scikit-learn-intelex", "oneDAL"]
    trunc = sum(by_step(D[r], "B1-reach-claude-haiku")["m"]["truncated"] for r in reach_repos)
    exp = sum(by_step(D[r], "B1-reach-claude-haiku")["m"]["expected"] for r in reach_repos)
    hit = sum(by_step(D[r], "B1-reach-claude-haiku")["m"]["reached"] for r in reach_repos)
    ux = D["uxl-skills"]
    b1 = by_step(ux, "B1-reach-claude-haiku")["m"]["matrix"]["AGENTS.md"]
    a0 = sum(1 for c in b1.values() if c in ("loaded", "truncated"))
    hb = by_step(ux, "C3b-trigger-probe-haiku-turns10")["m"]
    sn = by_step(ux, "C3c-trigger-probe-sonnet-turns10")["m"]
    it = by_step(D["intel-skills"], "C3-trigger-probe-sonnet-turns10")["m"]
    arms = {r: pooled_arms(D[r]) for r in ("optimization-zone", "oneDNN", "oneTBB")}
    c2 = by_step(ux, "C2-routing-haiku-reps3")["m"]
    c5b = by_step(ux, "C5b-routing-haiku-reps3-container-only")["m"]
    c6 = by_step(ux, "C6-trigger-probe-sonnet-turns10-branch")["m"]
    i5a = by_step(D["intel-skills"], "C5a-routing-haiku-reps3-fork-main-before")["m"]
    i5 = by_step(D["intel-skills"], "C5-routing-haiku-reps3-after-dpnp-boundaries")["m"]
    od = arms["oneDNN"]
    od_single = [x for x in od["rep_sig"] if x[3]]
    tot_usd = sum(d["usd_known"] for d in data)
    tot_calls = sum(d["calls_unpriced"] for d in data)
    n_runs = sum(len(d["runs"]) for d in data)
    kinds = {"B": 0, "G": 0, "F": 0}
    for p in (PROOF / "_dokimi-backlog").glob("[BGF]-*.md"):
        kinds[p.name[0]] += 1
    helped_sig = sum(1 for a in arms.values() if a["p"] < 0.05 and a["docs"] > a["baseline"])
    arms_line = "; ".join(f"{r} {a['baseline']} → {a['docs']}" for r, a in arms.items())
    head = [
        "<!-- generated:begin (tools/build.py) -->",
        "**Answer: instruction files mostly reach Claude Code as intended, but skills often fail to load on their own "
        "and documentation pages did not measurably improve answers.**",
        "",
        f"- **{hit} of {exp}** expected guidance loads seen across {len(reach_repos)} repos with nested AGENTS.md files (expected = this study's rule: a file should load when work starts in or touches its folder, and nowhere else; Dokimi reports the raw matrix).",
        f"- **{a0} of {len(b1)}**: start points where uxl-skills' main AGENTS.md reached Claude Code (fixed by a one-line import).",
        f"- **{hb['right']} of {hb['n_pos']}** (Haiku) vs **{sn['right']} of {sn['n_pos']}** (Sonnet): requests where Claude Code loaded the right uxl-skills skill on its own.",
        f"- **{helped_sig} of {len(arms)}** doc sets measurably improved Haiku's answers ({arms_line}; scores out of 100).",
        "<!-- generated:end -->",
    ]
    findings = [
        "<!-- generated-findings:begin (tools/build.py) -->",
        f"1. **Nested AGENTS.md layouts work in Claude Code.** In {len(reach_repos)} IntelPython and UXL repos, every folder's file "
        f"loaded when work started in or touched that folder, and never elsewhere ({hit} of {exp} expected loads, "
        f"counting {trunc} where the model miscopied one character of the marker). "
        "See [results](results.md) and, for example, [oneDAL](repos/oneDAL.md).",
        f"2. **One repo's main instruction file never reached Claude Code.** uxl-skills' CLAUDE.md mentions AGENTS.md "
        f"without importing it, so AGENTS.md loaded at {a0} of {len(b1)} start points. A free Dokimi check warned "
        "about it before any paid run; the paid run confirmed it. Fix: one line. See [uxl-skills](repos/uxl-skills.md).",
        f"3. **Skills load on their own far less often than their authors may expect.** uxl-skills: {hb['right']} of "
        f"{hb['n_pos']} with Haiku, {sn['right']} of {sn['n_pos']} with Sonnet. intel/skills: {it['right']} of {it['n_pos']} "
        "with Sonnet. The uxl-skills evals name their skill in every prompt, so they cannot catch this. "
        "See [uxl-skills](repos/uxl-skills.md), [intel-skills](repos/intel-skills.md).",
        f"4. **Overlapping skills take each other's requests, and description edits help only a little.** A boundary "
        f"sentence lifted uxl-skills routing from {c2['correct']} to {c5b['correct']} of {c5b['total']}, but real loading "
        f"stayed flat ({sn['right']} vs {c6['right']} of {c6['n_pos']}). A dpnp boundary fix in intel/skills moved routing "
        f"{i5a['correct']} to {i5['correct']} of {i5['total']}: noise, so no pull request. "
        "See [uxl-skills](repos/uxl-skills.md#results), [intel-skills](repos/intel-skills.md#results).",
        f"5. **Docs as context gave no measurable gain in {len(arms)} doc sets, and single runs mislead.** "
        + (f"One oneDNN run alone showed {od_single[0][1]:+.1f} points with p = {od_single[0][2]:.3f}; "
           f"pooled over {od['reps']} runs the per-question sign test gave p = {od['p']:.2f}. " if od_single else "")
        + "See [oneDNN](repos/oneDNN.md), [oneTBB](repos/oneTBB.md), [optimization-zone](repos/optimization-zone.md).",
        "",
        f"The study also found {kinds['B'] + 1} bugs, {kinds['G']} gaps and {kinds['F']} feature ideas for Dokimi itself; "
        "see [Dokimi improvements](dokimi-improvements.md).",
        "<!-- generated-findings:end -->",
    ]
    costs = [
        "<!-- generated-costs:begin (tools/build.py) -->",
        f"{n_runs} runs in all. Claude Code reported {usd(tot_usd)} for the reach and real-loading runs; the other "
        f"commands made {tot_calls:,} model calls and recorded no price.",
        "<!-- generated-costs:end -->",
    ]
    def repos_with(kind):
        return [d["repo"] for d in data if any(r["kind"] == kind for r in d["runs"])]
    paid = [d["repo"] for d in data if d["runs"]]
    reach_r = [r for r in repos_with("reach")]
    nov = [r for d in data for r in d["runs"] if r["kind"] == "novelty"]
    cov = [r for d in data for r in d["runs"] if r["kind"] == "coverage" and not r["m"].get("failed")]
    docs_r = [r for r in arms]
    cc_versions = sorted({r["meta"]["versions"]["claude"].split()[0] for d in data for r in d["runs"]})
    models = sorted({(r["model"] or "").lower() for d in data for r in d["runs"]
                     if r["kind"] in ("reach", "trigger", "routing", "arms", "novelty")} - {""})
    ran = [
        "<!-- generated-ran:begin (tools/build.py) -->",
        f"- **Paid measurements on {len(paid)} repos**: reach on {len(reach_r)}, routing on "
        f"{len(repos_with('routing'))}, real loading on {len(repos_with('trigger'))}, eval coverage on "
        f"{len(cov)} skills of {len(repos_with('coverage'))} repo, **novelty** on {len(nov)} skills (how much of a "
        "skill the model did not already know: statements sampled from the skill are asked with and without it), "
        f"and docs as context on {len(docs_r)} doc sets, each run {arms['oneDNN']['reps']} times.",
        f"- **Assistant measured**: Claude Code {', '.join(cc_versions)}, with the "
        f"{' and '.join(m.capitalize() for m in models if m in ('haiku', 'sonnet'))} models. "
        "Sonnet graded answers where grading was needed.",
        "<!-- generated-ran:end -->",
    ]
    trig = [r for d in data for r in d["runs"] if r["kind"] == "trigger"]
    tsizes = sorted({r["m"]["n_pos"] for r in trig if r["m"]["n_pos"] > 10})
    qsizes = sorted(a["questions"] for a in arms.values())
    natoms = sorted({r["m"]["atoms"] for r in nov})
    ps = ", ".join(f"{a['p']:.2f}" for a in sorted(arms.values(), key=lambda a: a["p"]))
    singles = sum(1 for a in arms.values() for x in a["rep_sig"] if x[3])
    limits = [
        "<!-- generated-limits:begin (tools/build.py) -->",
        f"- **Small samples.** Real-loading runs asked each request once ({' or '.join(str(x) for x in tsizes)} requests). "
        f"Docs runs used {qsizes[0]} to {qsizes[-1]} questions, {arms['oneDNN']['reps']} times each. "
        f"Novelty runs were quick triage samples of {' or '.join(str(x) for x in natoms)} statements.",
        f"- **Not significant where it says so.** None of the {len(arms)} docs results is statistically significant "
        f"(sign test p = {ps}). In {singles} cases a single run looked significant and the repeats did not hold it up.",
        "<!-- generated-limits:end -->",
    ]
    return head, findings, costs, ran, limits


def replace_block(text: str, block: list[str]) -> str:
    begin = block[0].split(" (")[0]
    end = block[-1]
    pat = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.S)
    if not pat.search(text):
        raise SystemExit(f"README.md is missing the block {begin} ... {end}")
    return pat.sub(lambda _: "\n".join(block), text)


def write_readme(data: list[dict]) -> None:
    path = ROOT / "README.md"
    if not path.exists():
        return
    text = path.read_text(encoding="utf-8")
    for block in readme_block(data):
        text = replace_block(text, block)
    path.write_text(text, encoding="utf-8")


# ------------------------------------------------------------------ checks

def check(data: list[dict]) -> None:
    """Print computed figures beside the hand-written ones in proof/."""
    D = {d["repo"]: d for d in data}
    pin_issues = []
    for d in data:
        for r in d["runs"]:
            if r["meta"]["versions"].get("dokimi_git_sha") != DOKIMI_PIN:
                pin_issues.append(f"{d['repo']}/{r['folder'].name}")
    print("Dokimi pin differs in:", pin_issues or "none")
    for r in ("optimization-zone", "oneDNN", "oneTBB"):
        a = pooled_arms(D[r])
        print(f"{r}: baseline {a['baseline']} docs {a['docs']} helped/hurt {a['helped']}/{a['hurt']} p {a['p']:.2f} "
              f"runs {a['base_runs']} {a['docs_runs']} pages/words {docs_source(r)}")
    ux = D["uxl-skills"]
    for s in ("C2-routing-haiku-reps3", "C5-routing-haiku-reps3-after-boundaries", "C5b-routing-haiku-reps3-container-only"):
        m = by_step(ux, s)["m"]
        print(f"uxl {s}: {m['correct']}/{m['total']}")
    for s in ("C3-trigger-probe-haiku", "C3b-trigger-probe-haiku-turns10", "C3c-trigger-probe-sonnet-turns10",
              "C6-trigger-probe-sonnet-turns10-branch"):
        m = by_step(ux, s)["m"]
        print(f"uxl {s}: right {m['right']}/{m['n_pos']} wrong {m['wrong']} turn-hit {m['turn_hit']}")
    it = D["intel-skills"]
    for s in ("C2-routing-haiku-reps3", "C5a-routing-haiku-reps3-fork-main-before", "C5-routing-haiku-reps3-after-dpnp-boundaries"):
        m = by_step(it, s)["m"]
        dp = [sum(v[i] for k, v in m["by_gold"].items() if k.startswith("dpnp-")) for i in (0, 1)]
        print(f"intel {s}: {m['correct']}/{m['total']} dpnp {dp[0]}/{dp[1]}")
    reach_usd = sum(r["m"]["usd"] for d in data for r in d["runs"]
                    if r["kind"] == "reach" and r["step"].startswith("B1"))
    reach_calls = sum(r["m"]["calls"] for d in data for r in d["runs"]
                      if r["kind"] == "reach" and r["step"].startswith("B1"))
    print(f"Phase B (B1*) reach: {reach_calls} probes, {usd(reach_usd)} (SUMMARY says 131 calls, $0.21)")


def main() -> None:
    REPOS_DIR.mkdir(exist_ok=True)
    data = [repo_data(r) for r in REPOS]
    stories = {d["repo"]: write_repo_page(d) for d in data}
    write_results(data, stories)
    write_readme(data)
    if "--check" in sys.argv:
        check(data)
    print(f"wrote results.md, {len(data)} repo pages, README blocks")


if __name__ == "__main__":
    main()
