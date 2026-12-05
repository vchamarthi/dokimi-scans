#!/usr/bin/env python3
"""Pin each repo and capture its full context before any paid run (free, no model calls).

Writes reports/dokimi-runs/<repo>/00-context/: context.json (machine) and CONTEXT.md (human),
plus the raw free Dokimi outputs (scan, inspect, budget, catalog check, reach dry-run).
"""
import collections, hashlib, json, pathlib, subprocess, sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
CO = ROOT / "_checkouts"
DOKIMI = pathlib.Path("<dokimi>/dokimi")  # pinned intel/dokimi main worktree
REPOS = {
    "mkl_umath": "IntelPython/mkl_umath", "mkl_fft": "IntelPython/mkl_fft",
    "mkl_random": "IntelPython/mkl_random", "mkl-service": "IntelPython/mkl-service",
    "dpctl": "IntelPython/dpctl", "dpnp": "IntelPython/dpnp",
    "scikit-learn-intelex": "uxlfoundation/scikit-learn-intelex", "oneDAL": "uxlfoundation/oneDAL",
    "oneDNN": "uxlfoundation/oneDNN", "oneTBB": "uxlfoundation/oneTBB", "oneDPL": "uxlfoundation/oneDPL",
    "uxl-skills": "uxlfoundation/skills", "intel-skills": "intel/skills",
    "optimization-zone": "intel/optimization-zone", "xgboost": "dmlc/xgboost",
}
SKILL_REPOS = {"uxl-skills", "intel-skills", "optimization-zone"}
GUIDE = ("AGENTS.md", "CLAUDE.md", "CLAUDE.local.md", "GEMINI.md", "copilot-instructions.md", "SKILL.md", ".cursorrules")
SINCE = "2026-09-01"


def run(cmd, cwd=None, timeout=900):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    return p.returncode, p.stdout, p.stderr


def git(repo, *a):
    return run(["git", "-C", str(CO / repo), *a])[1].strip()


def ensure(repo, slug):
    d = CO / repo
    if not d.exists():
        run(["git", "clone", "-q", f"--shallow-since={SINCE}", f"https://github.com/{slug}", str(d)], timeout=1800)
    return d


def dok(*args):
    return run(["uv", "run", "--quiet", "--project", str(DOKIMI), "dokimi", *args], cwd=DOKIMI, timeout=1800)


def capture(repo, slug):
    d = ensure(repo, slug)
    out = ROOT / repo / "00-context"; out.mkdir(parents=True, exist_ok=True)
    files = git(repo, "ls-files").splitlines()
    ext = collections.Counter(pathlib.Path(f).suffix or "(none)" for f in files)
    guidance = []
    for f in files:
        if pathlib.Path(f).name in GUIDE:
            b = (d / f).read_bytes() if (d / f).is_file() else b""
            guidance.append({"path": f, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest(),
                             "is_symlink": (d / f).is_symlink()})
    shas = git(repo, "rev-list", "HEAD", f"--since={SINCE}").splitlines()
    ai = [s for s in shas if any(k in git(repo, "show", "-s", "--format=%B", s).lower()
                                 for k in ("co-authored-by: claude", "co-authored-by: copilot", "co-authored-by: codex"))]
    ctx = {
        "repo": repo, "upstream": slug, "pinned_sha": git(repo, "rev-parse", "HEAD"),
        "pinned_date": git(repo, "show", "-s", "--format=%cI", "HEAD"),
        "tracked_files": len(files), "top_extensions": ext.most_common(10),
        "test_files": sum(1 for f in files if "test" in f.lower()),
        "ci_workflows": sorted(f for f in files if f.startswith(".github/workflows/")),
        "build_files": sorted(f for f in files if pathlib.Path(f).name in (
            "pyproject.toml", "setup.py", "meson.build", "CMakeLists.txt", "MODULE.bazel", "makefile", "Makefile")
            and f.count("/") <= 1),
        "guidance_files": guidance, "guidance_total_bytes": sum(g["bytes"] for g in guidance),
        f"commits_since_{SINCE}": len(shas), "ai_credited_commits": len(ai),
    }
    free = {}
    for name, args in [("scan", ["repo", "scan", str(d), "--json"]),
                       ("inspect", ["repo", "inspect", str(d), "--json"]),
                       ("budget", ["repo", "budget", str(d), "--json"]),
                       ("reach-dryrun-claude", ["repo", "reach", str(d), "--model", "haiku", "--dry-run"]),
                       ("reach-dryrun-codex", ["repo", "reach", str(d), "--model", "gpt-5.6-sol", "--harness", "codex", "--dry-run"])]:
        rc, so, se = dok(*args)
        (out / f"{name}.json").write_text(so); (out / f"{name}.stderr.txt").write_text(se)
        free[name] = rc
    if repo in SKILL_REPOS:
        rc, so, se = dok("catalog", "check", "--root", str(d), "--format", "json")
        (out / "catalog-check.json").write_text(so); free["catalog-check"] = rc
    try:
        ctx["reach_runs_per_harness"] = len(json.loads((out / "reach-dryrun-claude.json").read_text())["runs"])
    except Exception:  # noqa: BLE001
        ctx["reach_runs_per_harness"] = None
    ctx["free_check_exit_codes"] = free
    (out / "context.json").write_text(json.dumps(ctx, indent=1))
    md = [f"# Context: {repo}", "", f"- Upstream: {slug}", f"- Pinned: `{ctx['pinned_sha']}` ({ctx['pinned_date']})",
          f"- Tracked files: {ctx['tracked_files']}; test files: {ctx['test_files']}; CI workflows: {len(ctx['ci_workflows'])}",
          f"- Commits since {SINCE}: {len(shas)}; AI-credited: {len(ai)}",
          f"- Guidance files: {len(guidance)} ({ctx['guidance_total_bytes']} bytes)",
          f"- Reach probe runs per harness: {ctx['reach_runs_per_harness']}", "", "| Guidance file | Bytes | sha256 |", "|---|---|---|"]
    md += [f"| {g['path']} | {g['bytes']} | `{g['sha256'][:12]}` |" for g in guidance]
    md += ["", "Free Dokimi outputs in this folder: " + ", ".join(f"{k} (exit {v})" for k, v in free.items())]
    (out / "CONTEXT.md").write_text("\n".join(md) + "\n")
    print(f"{repo}: {ctx['pinned_sha'][:10]} guidance={len(guidance)} reach_runs={ctx['reach_runs_per_harness']}", flush=True)


if __name__ == "__main__":
    CO.mkdir(exist_ok=True)
    for r in (sys.argv[1:] or REPOS):
        capture(r, REPOS[r])
