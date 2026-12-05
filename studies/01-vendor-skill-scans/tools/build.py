#!/usr/bin/env python3
"""Build the study pages from the proof ledgers.

Reads proof/audit.json, proof/pins.json, proof/effects.json and each vendor's
proof/<vendor>/verdicts.json and commands.json. Writes results.md,
vendors/<slug>.md, README.md and false-alarms.md.

Every count in the output comes from those files, and every GitHub permalink
is pinned to the scanned commit here. Prose, link paths and line anchors live in
tools/content.py and tools/templates/. Standard library only.

    python3 tools/build.py            # write the pages
    python3 tools/build.py --check    # fail if a written page is out of date
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDY = HERE.parent
PROOF = STUDY / "proof"
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE))
import content  # noqa: E402

VERDICTS = ("real", "false", "unclear", "info")


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


AUDIT = load(PROOF / "audit.json")
PINS = {p["repository"]: p for p in load(PROOF / "pins.json")}
EFFECTS = load(PROOF / "effects.json")
VENDORS = content.VENDORS
BY_SLUG = {v["slug"]: v for v in VENDORS}


class BuildError(Exception):
    pass


# ---------------------------------------------------------------- data -----

def repo_of(key):
    """'NVIDIA__skills' -> 'NVIDIA/skills' (checked against pins.json)."""
    repo = key.replace("__", "/", 1)
    if repo not in PINS:
        raise BuildError(f"{key}: no pin for {repo}")
    return repo


def vendor_data(v):
    key = v["key"]
    if key not in AUDIT:
        raise BuildError(f"{key}: not in audit.json")
    rows = load(PROOF / key / "verdicts.json")
    counts = Counter(r["verdict"] for r in rows)
    review = AUDIT[key]["review"]
    for verdict in VERDICTS:
        if counts.get(verdict, 0) != review.get(verdict, 0):
            raise BuildError(f"{key}: ledger {verdict}={counts.get(verdict, 0)} but audit.json says {review.get(verdict, 0)}")
    commands = load(PROOF / key / "commands.json")["commands"]
    repo = repo_of(key)
    pin = PINS[repo]
    if AUDIT[key]["revision"] != pin["sha"]:
        raise BuildError(f"{key}: audit revision differs from pin")
    return {"rows": rows, "counts": counts, "commands": commands, "repo": repo, "pin": pin}


DATA = {v["slug"]: vendor_data(v) for v in VENDORS}
if set(v["key"] for v in VENDORS) != set(AUDIT):
    raise BuildError("content.py vendors and audit.json repositories differ")


def count(slug, verdict, code="*", prefix=None):
    n = 0
    for r in DATA[slug]["rows"]:
        if verdict != "*" and r["verdict"] != verdict:
            continue
        if code != "*" and r["code"] != code:
            continue
        if prefix and not r["location"].startswith(prefix):
            continue
        n += 1
    return n


def global_count(verdict, code="*"):
    if verdict == "judged":
        return sum(global_count(v, code) for v in ("real", "false", "unclear"))
    return sum(count(s, verdict, code) for s in DATA)


def false_by_code():
    c = Counter()
    for s in DATA:
        for r in DATA[s]["rows"]:
            if r["verdict"] == "false":
                c[r["code"]] += 1
    return c


def replay_totals():
    before = sum(sum(e["before"].values()) for e in EFFECTS.values())
    after = sum(sum(e["after"].values()) for e in EFFECTS.values())
    return before, after


def replay_change_by_code():
    c = Counter()
    for e in EFFECTS.values():
        for code, delta in e["change"].items():
            c[code] += delta
    return c


def vendors_with_real(codes):
    return sum(1 for s in DATA if any(count(s, "real", c) for c in codes))


def fmt_int(n):
    return f"{n:,}"


def signed(n):
    return f"{n:+,}" if n else "0"


# ------------------------------------------------------------- links ------

def blob_url(slug, path):
    d = DATA[slug]
    return f"{d['pin']['url']}/blob/{d['pin']['sha']}/{path}"


def tree_url(slug):
    d = DATA[slug]
    return f"{d['pin']['url']}/tree/{d['pin']['sha']}"


def split_location(loc):
    m = re.match(r"^(.*?):(\d+)$", loc)
    if m:
        return m.group(1), int(m.group(2))
    return loc, None


def row_text(r):
    return " ".join(str(r.get(k, "")) for k in ("location", "proof", "message", "reported", "claim"))


def select_row(slug, sel):
    verdict, code, loc = sel
    hits = [r for r in DATA[slug]["rows"]
            if r["verdict"] == verdict and r["code"] == code and r["location"].startswith(loc)]
    if not hits:
        raise BuildError(f"{slug}: no ledger row matches {sel}")
    return hits[0]


def check_anchor_in_row(slug, row, path):
    """An 'at'/'links' path must be named by the row, and its line must appear there."""
    text = row_text(row)
    file_part, _, anchor = path.partition("#")
    base = file_part.rstrip("/").split("/")[-1]
    if base not in text and base not in ("README.md",):
        return  # context link (verified separately against GitHub)
    m = re.match(r"L(\d+)", anchor)
    if m and m.group(1) not in text and not in_notes(slug, file_part, anchor):
        raise BuildError(f"{slug}: line {m.group(1)} of {path} is in neither its ledger row nor the reviewer notes")


def in_notes(slug, file_part, anchor):
    """True when the reviewer notes link to this file at this line."""
    notes = (PROOF / next(v["key"] for v in VENDORS if v["slug"] == slug) / "notes.md").read_text(encoding="utf-8")
    sha = DATA[slug]["pin"]["sha"]
    target = f"/blob/{sha}/{file_part}#{anchor}"
    return any(target in url for url in re.findall(r"https://github\.com/[^)\s]+", notes))


def row_link(slug, row, at=None):
    sha = DATA[slug]["pin"]["sha"]
    if at:
        file_path, _ = split_location(row["location"])
        base_dir = file_path.rsplit("/", 1)[0] if "/" in file_path else ""
        full = f"{base_dir}/{at}" if base_dir else at
        check_anchor_in_row(slug, row, full)
        return blob_url(slug, full), full.split("#")[0]
    links = row.get("source_links") or []
    if links:
        if sha not in links[0]:
            raise BuildError(f"{slug}: source link not at pinned commit: {links[0]}")
        path = links[0].split(f"/blob/{sha}/", 1)[1].split("#")[0]
        return links[0], path
    path, line = split_location(row["location"])
    if path in (".", "repository"):
        return tree_url(slug), "repository"
    return blob_url(slug, path + (f"#L{line}" if line else "")), path


# -------------------------------------------------------- placeholders ----

def facts_global():
    before, after = replay_totals()
    fb = false_by_code()
    top = fb.most_common(2)
    change = replay_change_by_code()
    commands = sum(len(DATA[s]["commands"]) for s in DATA)
    checks = sorted({c["check"] for s in DATA for c in DATA[s]["commands"]})
    model_calls = sum(AUDIT[k]["baseline"].get("model_calls", 0) for k in AUDIT)
    seconds = sum(c["seconds"] for s in DATA for c in DATA[s]["commands"])
    after_commits = {AUDIT[k].get("after_commit") for k in AUDIT}
    if len(after_commits) != 1:
        raise BuildError("replay commits differ between repositories")
    return {
        "repos": fmt_int(len(DATA)),
        "skill_files": fmt_int(sum(DATA[s]["pin"]["tracked_skill_files"] for s in DATA)),
        "commands": fmt_int(commands),
        "command_kinds": fmt_int(len(checks)),
        "command_minutes": f"{seconds / 60:.1f}",
        "model_calls": fmt_int(model_calls),
        "spend": "$0" if model_calls == 0 else "unknown",
        "scan_date": content.SCAN_DATE,
        "fix_pr": content.FIX_PR_URL,
        "dokimi_sha": commands_dokimi_sha(),
        "dokimi_sha7": commands_dokimi_sha()[:7],
        "replay_sha7": next(iter(after_commits))[:7],
        "replay_before": fmt_int(before),
        "replay_after": fmt_int(after),
        "replay_drop": fmt_int(before - after),
        "top1_code": top[0][0],
        "top1": fmt_int(top[0][1]),
        "top2_code": top[1][0],
        "top2": fmt_int(top[1][1]),
        "top2_sum": fmt_int(top[0][1] + top[1][1]),
        "unused_drop": fmt_int(-change.get("bundle-file-unreferenced", 0)),
        "typecheck_new": fmt_int(sum(1 for e in EFFECTS.values() if e["change"].get("checks.typecheck.missing", 0) > 0)),
        "vendors_links": fmt_int(vendors_with_real(["link", "link-escapes-skill", "link-missing", "path-missing"])),
        "vendors_installs": fmt_int(vendors_with_real(["install-unpinned", "pipe-to-shell"])),
        "vendors_models": fmt_int(vendors_with_real(["legacy-model-id"])),
        "vendors_format": fmt_int(vendors_with_real(["name-mismatch", "name-format", "frontmatter-parse", "description-too-long", "skill-load"])),
        "vendors_zero_false": fmt_int(sum(1 for s in DATA if count(s, "false") == 0)),
        "vendors_zero_real": fmt_int(sum(1 for s in DATA if count(s, "real") == 0)),
        "real_share": f"{100 * global_count('real') / global_count('judged'):.0f}%",
        "false_share": f"{100 * global_count('false') / global_count('judged'):.0f}%",
        "nvidia_share_real": f"{100 * count('nvidia', 'real') / global_count('real'):.0f}%",
        "nvidia_plugin_real": f"{100 * count('nvidia', 'real', '*', 'plugins/') / count('nvidia', 'real'):.0f}%",
    }


def commands_dokimi_sha():
    shas = {load(PROOF / AUDIT_KEY / "commands.json")["dokimi"] for AUDIT_KEY in AUDIT}
    if len(shas) != 1:
        raise BuildError("vendor scans used different Dokimi revisions")
    return next(iter(shas))


def facts_vendor(slug):
    d = DATA[slug]
    f = {
        "judged": fmt_int(count(slug, "real") + count(slug, "false") + count(slug, "unclear")),
        "skill_files": fmt_int(d["pin"]["tracked_skill_files"]),
    }
    if d["pin"]["sha"] != d["pin"]["head_at_recheck"]:
        f["head_moved"] = f"the scan used commit `{d['pin']['sha'][:8]}`; a later check found `{d['pin']['head_at_recheck'][:8]}`"
    else:
        f["head_moved"] = "the scanned commit was still the branch head when re-checked"
    if slug == "stripe":
        real = [r for r in d["rows"] if r["verdict"] == "real"]
        source = [r for r in real if r["location"].startswith("skills/")]
        if not source or len(real) % len(source):
            raise BuildError("stripe: copies do not divide evenly")
        f["source_conditions"] = fmt_int(len(source))
        f["copies_each"] = fmt_int(len(real) // len(source))
    return f


GLOBAL = facts_global()
PH = re.compile(r"\{(n|g|v|url|vurl|fact|page):([^{}]*)\}")


def render(text, slug=None):
    def sub(m):
        kind, arg = m.group(1), m.group(2)
        if kind == "n":
            total = 0
            for part in arg.split("+"):
                verdict, _, code = part.partition(":")
                code, _, prefix = code.partition("@")
                total += count(slug, verdict, code or "*", prefix or None)
            return fmt_int(total)
        if kind == "g":
            verdict, _, code = arg.partition(":")
            return fmt_int(global_count(verdict, code or "*"))
        if kind == "v":
            vslug, verdict, *code = arg.split(":")
            return fmt_int(count(vslug, verdict, code[0] if code else "*"))
        if kind in ("url", "vurl"):
            if kind == "vurl":
                vslug, _, arg = arg.partition(":")
            else:
                vslug = slug
            path, _, label = arg.partition("|")
            return f"[{label or path.split('#')[0]}]({blob_url(vslug, path)})"
        if kind == "fact":
            if slug and arg in facts_vendor(slug):
                return facts_vendor(slug)[arg]
            if arg in GLOBAL:
                return GLOBAL[arg]
            raise BuildError(f"unknown fact {arg}")
        if kind == "page":
            return f"vendors/{arg}.md"
        raise BuildError(m.group(0))

    out = PH.sub(sub, text)
    if re.search(r"\{(n|g|v|url|vurl|fact|page):", out):
        raise BuildError(f"unresolved placeholder in: {out[:120]}")
    return out


def cell(text):
    return text.replace("|", "\\|").replace("\n", " ")


# -------------------------------------------------------------- pages -----

def results_page():
    lines = [
        "<!-- Generated by tools/build.py from proof/. Do not edit by hand. -->",
        "# Results by repository",
        "",
        render(
            "Each row is one public repository, scanned at the commit shown. "
            "Counts are finding occurrences: one flag at one place. "
            "A finding that repeats in several packaged copies is counted once per copy. "
            "**Real** means a person confirmed the problem in the source. "
            "**False** means the source showed Dokimi was wrong. "
            "**Unclear** means the source alone could not settle it. "
            "A further {g:info} rows were information or repeats and are not counted here. "
            "See the [README](README.md) for what the terms mean and what the numbers cannot tell you."
        ),
        "",
        "| Vendor | Repository at scanned commit | Skill files | Real | False | Unclear | What stood out | Details |",
        "|---|---|---:|---:|---:|---:|---|---|",
    ]
    tot = Counter()
    for v in VENDORS:
        s = v["slug"]
        d = DATA[s]
        c = {k: count(s, k) for k in ("real", "false", "unclear")}
        tot.update(c)
        tot["files"] += d["pin"]["tracked_skill_files"]
        lines.append(
            f"| {cell(v['name'])} | [{d['repo']} @ `{d['pin']['sha'][:8]}`]({tree_url(s)}) | "
            f"{fmt_int(d['pin']['tracked_skill_files'])} | {fmt_int(c['real'])} | {fmt_int(c['false'])} | {fmt_int(c['unclear'])} | "
            f"{cell(render(v['headline'], s))} | [{cell(v['name'])} page](vendors/{s}.md) · [proof](proof/{v['key']}/) |"
        )
    lines.append(
        f"| **Total** | {fmt_int(len(VENDORS))} repositories | **{fmt_int(tot['files'])}** | **{fmt_int(tot['real'])}** | "
        f"**{fmt_int(tot['false'])}** | **{fmt_int(tot['unclear'])}** | | |"
    )
    lines += [
        "",
        "## Replay with the Dokimi fixes",
        "",
        render(
            "The same vendor commits were scanned again with a Dokimi build that includes the fixes described in "
            "[false-alarms.md](false-alarms.md). Those fixes are in a [draft pull request]({fact:fix_pr}) and not yet in a Dokimi release. "
            "The counts below are all flags of the compared kinds, not only false alarms, so a drop is not the same as false alarms removed."
        ),
        "",
        "| Repository | Flags before | Flags after | Change |",
        "|---|---:|---:|---:|",
    ]
    for v in VENDORS:
        e = EFFECTS[DATA[v["slug"]]["repo"]]
        b, a = sum(e["before"].values()), sum(e["after"].values())
        lines.append(f"| [{DATA[v['slug']]['repo']}](vendors/{v['slug']}.md) | {fmt_int(b)} | {fmt_int(a)} | {signed(a - b)} |")
    b, a = replay_totals()
    lines.append(f"| **Total** | **{fmt_int(b)}** | **{fmt_int(a)}** | **{signed(a - b)}** |")
    lines += ["", "Source: [proof/audit.json](proof/audit.json), [proof/pins.json](proof/pins.json), [proof/effects.json](proof/effects.json) and each repository's `verdicts.json`.", ""]
    return "\n".join(lines)


def item(slug, entry, with_why):
    row = select_row(slug, entry["sel"])
    url, path = row_link(slug, row, entry.get("at"))
    title = render(entry["title"], slug)
    text = render(entry["text"], slug)
    out = [f"- **{title}.** {text}"]
    if with_why and entry.get("why"):
        out.append(f"  *Why it matters:* {render(entry['why'], slug)}")
    refs = [f"[`{path}`]({url})"] if path != "repository" else []
    for label, p in entry.get("links", []):
        check_anchor_in_row(slug, row, p)
        refs.append(f"[{label}]({blob_url(slug, p)})")
    if refs:
        out.append("  Source: " + " · ".join(refs))
    return "\n".join(out)


def rule_table(slug):
    codes = Counter()
    by = {}
    for r in DATA[slug]["rows"]:
        if r["verdict"] in ("real", "false", "unclear"):
            by.setdefault(r["code"], Counter())[r["verdict"]] += 1
            codes[r["code"]] += 1
    lines = ["| Rule | Real | False | Unclear |", "|---|---:|---:|---:|"]
    for code, _ in sorted(codes.items(), key=lambda kv: (-kv[1], kv[0])):
        c = by[code]
        lines.append(f"| `{code}` | {fmt_int(c['real'])} | {fmt_int(c['false'])} | {fmt_int(c['unclear'])} |")
    return lines


def vendor_page(v):
    s = v["slug"]
    d = DATA[s]
    c = {k: count(s, k) for k in VERDICTS}
    e = EFFECTS[d["repo"]]
    b, a = sum(e["before"].values()), sum(e["after"].values())
    secs = sum(x["seconds"] for x in d["commands"])
    lines = [
        "<!-- Generated by tools/build.py from proof/ and tools/content.py. Do not edit by hand. -->",
        f"# {v['name']}: `{d['repo']}`",
        "",
        f"**{render(v['verdict'], s)}**",
        "",
        f"Scanned commit: [`{d['pin']['sha'][:12]}`]({tree_url(s)}) on `{d['pin']['default_branch']}` · "
        f"scanned {content.SCAN_DATE} · {fmt_int(d['pin']['tracked_skill_files'])} skill files · "
        f"{fmt_int(len(d['commands']))} free commands in {secs:.0f} seconds · {fmt_int(AUDIT[v['key']]['baseline'].get('model_calls', 0))} model calls",
        "",
        render(v["context"], s),
        "",
        "## Numbers",
        "",
        "| Real | False alarm | Unclear | Information or repeat |",
        "|---:|---:|---:|---:|",
        f"| {fmt_int(c['real'])} | {fmt_int(c['false'])} | {fmt_int(c['unclear'])} | {fmt_int(c['info'])} |",
        "",
        "These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. "
        "Terms are explained in the [study README](../README.md#terms-used).",
        "",
    ]
    if c["real"] + c["false"] + c["unclear"]:
        lines += ["Judged flags by rule:", ""] + rule_table(s) + [""]
    lines += ["## What Dokimi found", ""]
    if v["highlights"]:
        lines += [item(s, h, True) for h in v["highlights"]]
    else:
        lines.append("No flag in this repository was confirmed as a real problem.")
    lines += ["", "## Where Dokimi was wrong", ""]
    if v["false_alarms"]:
        lines += [item(s, f, False) for f in v["false_alarms"]]
    else:
        lines.append("No flag in this repository was judged a false alarm.")
    if v.get("unclear"):
        lines += ["", "Unclear:", ""] + [item(s, u, False) for u in v["unclear"]]
    lines += [
        "",
        "## After the Dokimi fixes",
        "",
        f"Replaying the same commit with the fixed scanner: {fmt_int(b)} flags before, {fmt_int(a)} after ({signed(a - b)}). "
        f"The fixes are in a [draft pull request]({content.FIX_PR_URL}), not yet in a Dokimi release. "
        "See [false-alarms.md](../false-alarms.md).",
        "",
    ]
    if e["change"]:
        lines += ["| Rule | Change |", "|---|---:|"]
        lines += [f"| `{k}` | {signed(val)} |" for k, val in sorted(e["change"].items())]
        lines.append("")
    lines += [
        "## Proof",
        "",
        f"- [Proof folder](../proof/{v['key']}/): command receipts, raw JSON output and every verdict.",
        f"- [Reviewer notes](../proof/{v['key']}/notes.md) with source links for each judgment.",
        f"- [Every verdict](../proof/{v['key']}/verdicts.json) (machine-readable ledger).",
        f"- [Exact commands](../proof/{v['key']}/commands.json) with exit codes and timings.",
        "",
    ]
    return "\n".join(lines)


def false_alarm_table():
    fb = false_by_code()
    change = replay_change_by_code()
    lines = [
        "| Rule | False alarms | What it checks | Why it was wrong | Flags changed by the fixes | Still needs a person |",
        "|---|---:|---|---|---:|---|",
    ]
    for code, n in fb.most_common():
        if code not in content.FALSE_ALARM_CAUSES:
            raise BuildError(f"false-alarms: no explanation for {code}")
        what, why, human = content.FALSE_ALARM_CAUSES[code]
        delta = change.get(code, 0)
        lines.append(f"| `{code}` | {fmt_int(n)} | {cell(what)} | {cell(why)} | {signed(delta)} | {cell(human)} |")
    lines.append(f"| **Total** | **{fmt_int(sum(fb.values()))}** | | | | |")
    return "\n".join(lines)


def false_by_vendor_table():
    lines = ["| Repository | False alarms | Real | Most common false rule |", "|---|---:|---:|---|"]
    for v in sorted(VENDORS, key=lambda v: -count(v["slug"], "false")):
        s = v["slug"]
        c = Counter(r["code"] for r in DATA[s]["rows"] if r["verdict"] == "false")
        top = f"`{c.most_common(1)[0][0]}` ({fmt_int(c.most_common(1)[0][1])})" if c else "none"
        lines.append(f"| [{DATA[s]['repo']}](vendors/{s}.md) | {fmt_int(count(s, 'false'))} | {fmt_int(count(s, 'real'))} | {top} |")
    return "\n".join(lines)


def template(name, extra):
    text = (HERE / "templates" / name).read_text(encoding="utf-8")
    for k, val in extra.items():
        text = text.replace("{{" + k + "}}", val)
    if "{{" in text:
        raise BuildError(f"{name}: unresolved block")
    return "<!-- Generated by tools/build.py from tools/templates/" + name + ". Do not edit by hand. -->\n" + render(text)


# ------------------------------------------------------------- checks -----

def check_relative_links(path, text):
    for target in re.findall(r"\]\(([^)]+)\)", text):
        if target.startswith(("http://", "https://", "#")):
            continue
        t = target.split("#")[0]
        if not (path.parent / t).exists():
            raise BuildError(f"{path.relative_to(STUDY)}: broken relative link {target}")


def main():
    pages = {STUDY / "results.md": results_page()}
    for v in VENDORS:
        pages[STUDY / "vendors" / f"{v['slug']}.md"] = vendor_page(v)
    pages[STUDY / "false-alarms.md"] = template("false-alarms.tmpl.md", {
        "FALSE_TABLE": false_alarm_table(),
        "FALSE_BY_VENDOR": false_by_vendor_table(),
    })
    pages[STUDY / "README.md"] = template("README.tmpl.md", {})
    (STUDY / "vendors").mkdir(exist_ok=True)
    stale = []
    for path, text in pages.items():
        if "--check" in sys.argv:
            if not path.exists() or path.read_text(encoding="utf-8") != text:
                stale.append(str(path.relative_to(STUDY)))
        else:
            path.write_text(text, encoding="utf-8")
    for path, text in pages.items():
        check_relative_links(path, text)
    if stale:
        print("out of date: " + ", ".join(stale))
        return 1
    print(f"{'checked' if '--check' in sys.argv else 'wrote'} {len(pages)} pages")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except BuildError as exc:
        print(f"build error: {exc}", file=sys.stderr)
        sys.exit(2)
