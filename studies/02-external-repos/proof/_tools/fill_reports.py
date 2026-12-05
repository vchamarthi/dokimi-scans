#!/usr/bin/env python3
"""Fill the machine-derivable parts of every run REPORT.md and every repo LAB_REPORT.md runs table.

Idempotent: generated parts live between <!-- auto:begin --> and <!-- auto:end --> markers and are
rewritten on each call; hand-written text outside them is kept. Free: reads saved files only.
"""
import glob, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
B, E = "<!-- auto:begin -->", "<!-- auto:end -->"


def load(p):
    try:
        return json.loads(pathlib.Path(p).read_text())
    except Exception:  # noqa: BLE001
        return None


def summarize(run):
    """(question, raw-results markdown, one-line outcome, validity dict) for one run folder."""
    step = run.name.split("__")[0]
    out = run / "out"
    lines, outcome = [], ""
    reach = load(out / "reach.json")
    if reach and "summary" in reach:
        q = "Which guidance files does Claude Code load, per start folder and after a file read?"
        s = reach["summary"]; c = s["by_class"]
        lines += [f"- Scenarios: {len(reach['scenarios'])}; files: {len(reach['files'])}",
                  f"- Cells: loaded {c['loaded']}, truncated {c['truncated']}, not loaded {c['not_loaded']}, error {c['error']}",
                  f"- Dokimi-reported cost: ${s.get('cost_usd') or 0:.4f} (subscription estimate)",
                  "", "| File | " + " | ".join(x["id"] for x in reach["scenarios"]) + " |",
                  "|---|" + "---|" * len(reach["scenarios"])]
        short = {"loaded": "L", "truncated": "T", "fetched": "F", "not_loaded": ".", "error": "E"}
        for f, row in s["matrix"].items():
            lines.append(f"| {f} | " + " | ".join(short[row[x["id"]]] for x in reach["scenarios"]) + " |")
        outcome = ("all cells errored" if c["error"] and not c["loaded"]
                   else f"{c['loaded']} loaded / {c['not_loaded']} not / {c['truncated']} T (T = marker copy errors, B-004)")
        return q, lines, outcome, {"errors": c["error"]}
    for name in ("trigger.json",):
        t = load(run / name)
        if t:
            q = "Does real Claude Code load the right skill for each request?"
            sm = list((t.get("summary") or t["skill_selection_summary"]).values())[0]
            lines += [f"- Status: {t['status']}; model {t.get('model')}; max turns {t.get('max_turns')}",
                      f"- Recall {sm['recall']}, misroute {sm['misroute_rate']}, false trigger {sm['false_trigger_rate']}",
                      f"- Runs that hit the turn limit: {t['max_turns_hit']} ({t['max_turns_no_load']} before any skill load)",
                      f"- Not listed by Claude Code: {t['not_listed'] or 'none'}; Dokimi-reported cost ${t['cost_usd']}"]
            return q, lines, f"recall {sm['recall']}, misroute {sm['misroute_rate']} ({t['status']})", {"errors": sm["n_failed"]}
    r = load(run / "routing.json")
    if r:
        q = "Given only the skill descriptions, which skill does a model pick for each request?"
        m = r["result"].get("model")
        if m:
            n = m["noise"]; pq = n["per_query"]
            acc = sum(x["n_correct"] for x in pq) / max(1, sum(len(x["picks"]) for x in pq))
            lines += [f"- Model picks correct: {acc:.0%} of {sum(len(x['picks']) for x in pq)} calls; mean agreement {n.get('mean_agreement', '?')}",
                      "- Attractors: " + "; ".join(f"{a['skill']} took {a['wrongly_picked']} (from {', '.join(a['from'])})" for a in m["attractors"])]
            return q, lines, f"{acc:.0%} correct", {"errors": 0}
        lx = r["result"]["lexical"]
        lines += ["- Word-overlap floor only (no model). Attractors: " +
                  "; ".join(f"{a['skill']} {a['wrongly_picked']}" for a in lx["attractors"])]
        return q, lines, "lexical floor computed", {"errors": 0}
    cv = load(run / "coverage.json")
    if cv:
        s = cv["summary"]
        q = "Do the skill's own evals check what the skill asks for?"
        lines += [f"- {s['covered']} of {s['requirements']} requirements named by an eval check; {s['candidate_checks']} candidate checks proposed",
                  "- By section: " + "; ".join(f"{k} {v['covered']}/{v['total']}" for k, v in s["by_section"].items())]
        return q, lines, f"{s['covered']}/{s['requirements']} covered", {"errors": 0}
    nv = sorted(out.glob("novelty.json")) if out.exists() else []
    if nv:
        q = "How much of the skill is new to the model?"
        log = (run / "stdout.log").read_text() + (run / "stderr.log").read_text()
        for pat in (r"^added:.*$", r"^coverage:.*$"):
            m = re.search(pat, log, re.M)
            if m:
                lines.append("- " + m.group(0))
        return q, lines, (re.search(r"^added: [^,]*", log, re.M) or [""])[0], {"errors": 0}
    log = (run / "stdout.log").read_text()[-1500:] if (run / "stdout.log").exists() else ""
    return "See the step note.", ["```", log.strip()[-1200:], "```"], "see report", {"errors": None}


def put(text, block, after_heading):
    """Put block under after_heading, inside auto markers, replacing an earlier auto block there."""
    auto = f"{B}\n{block}\n{E}"
    if B in text:
        return re.sub(re.escape(B) + r".*?" + re.escape(E), lambda _: auto, text, count=1, flags=re.S)
    return text.replace(after_heading, after_heading + "\n" + auto, 1)


def fill_run(run):
    rep = run / "REPORT.md"
    if not rep.exists():
        return None
    meta = load(run / "meta.json") or {}
    q, lines, outcome, val = summarize(run)
    calls = meta.get("expected_model_calls")
    block = "\n".join([
        f"**Question:** {q}", "",
        "**Setup (from meta.json):** command above; model and flags as in the command; "
        f"Docker context `{meta.get('docker_context')}`; env names set: {', '.join(meta.get('env_names_set', [])) or 'none'}.",
        "Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).", "",
        "**Raw results:**", *lines, "",
        "**Validity (auto):**",
        f"- Exit code {meta.get('exit_code')}; stopped on a limit: {meta.get('stopped_on_limit')}",
        f"- Repo tree dirty at start: {meta.get('repo_dirty')}",
        f"- Errored cells: {val['errors']}",
        f"- Expected model calls: {calls if calls is not None else 'not stated'}",
        "", f"**Outcome:** {outcome}"])
    t = rep.read_text()
    t = put(t, block, "## 2. Question this run answers")
    rep.write_text(t)
    return {"step": meta.get("step"), "dir": run.name, "exit": meta.get("exit_code"),
            "calls": calls, "outcome": outcome, "hand": "Outcome (filled by hand)" in t or "Provenance" in t}


def main():
    for repo_dir in sorted(p for p in ROOT.iterdir() if (p / "LAB_REPORT.md").exists()):
        rows = [r for r in (fill_run(run) for run in sorted((repo_dir / "runs").glob("*__*"))) if r] \
            if (repo_dir / "runs").exists() else []
        lab = repo_dir / "LAB_REPORT.md"
        t = lab.read_text().replace("Status: planned.", "Status: in progress.")
        table = "\n".join(f"| {r['step']} | [{r['dir']}](runs/{r['dir']}/REPORT.md) | see report | "
                          f"{r['calls'] if r['calls'] is not None else '-'} | {r['exit']} | {r['outcome']}"
                          f"{' (hand notes)' if r['hand'] else ''} |" for r in rows) or "| - | no runs yet | | | | |"
        phase = [f"- [{p.stem}]({p.name})" for p in sorted(repo_dir.glob("PHASE-*.md"))]
        block = table + ("\n\nPhase reports:\n" + "\n".join(phase) if phase else "")
        t = put(t, block, "|---|---|---|---|---|---|")
        lab.write_text(t)
        print(f"{repo_dir.name}: {len(rows)} runs")


if __name__ == "__main__":
    main()
