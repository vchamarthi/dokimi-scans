#!/usr/bin/env python3
"""Run one Dokimi lab step and capture everything about it.

Usage:
  labrun.py --repo <name> --step <id> [--note TEXT] [--expect-calls N] -- <command...>

Inside the command, the token {RUN} is replaced by the run directory, so outputs
land in it (for example `--out-dir {RUN}/out`).

Creates reports/dokimi-runs/<repo>/runs/<step>__<UTC timestamp>/ with:
  meta.json     command, cwd, repo SHA, tool versions, docker context, env NAMES
                (never values), host, start/end, duration, exit code
  stdout.log    full stdout (also echoed live)
  stderr.log    full stderr (also echoed live)
  files.json    every file the run wrote under the run dir, size and sha256
  REPORT.md     the per-run lab report, header filled, analysis sections empty
A run that stops on a usage limit or rate limit is marked as such in meta.json.
"""
import argparse, datetime as dt, hashlib, json, os, pathlib, platform, shlex, subprocess, sys, threading

ROOT = pathlib.Path(__file__).resolve().parents[1]
REPOS = pathlib.Path(os.environ.get("LAB_REPOS", ROOT / "_checkouts"))
LIMIT_RE = __import__("re").compile(r"usage limit|rate[ _]limit|overloaded|quota exceeded|\b(?:status|http|error)[: ]+429\b")


def sh(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout.strip()
    except Exception as e:  # noqa: BLE001 - recorded, not fatal
        return f"unavailable: {e.__class__.__name__}"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def pump(src, sink, echo):
    for line in iter(src.readline, ""):
        sink.write(line); sink.flush(); echo.write(line); echo.flush()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--step", required=True)
    ap.add_argument("--note", default="")
    ap.add_argument("--expect-calls", type=int)
    ap.add_argument("cmd", nargs=argparse.REMAINDER)
    a = ap.parse_args()
    cmd = a.cmd[1:] if a.cmd and a.cmd[0] == "--" else a.cmd
    if not cmd:
        sys.exit("no command")
    start = dt.datetime.now(dt.timezone.utc)
    run = ROOT / a.repo / "runs" / f"{a.step}__{start.strftime('%Y%m%dT%H%M%SZ')}"
    run.mkdir(parents=True)
    cmd = [c.replace("{RUN}", str(run)) for c in cmd]
    checkout = REPOS / a.repo
    meta = {
        "schema": "dokimi-lab-run.v1", "repo": a.repo, "step": a.step, "note": a.note,
        "expected_model_calls": a.expect_calls, "command": cmd, "command_shell": shlex.join(cmd),
        "cwd": os.getcwd(), "started_utc": start.isoformat(),
        "repo_checkout": str(checkout),
        "repo_sha": sh(["git", "-C", str(checkout), "rev-parse", "HEAD"]),
        "repo_dirty": bool(sh(["git", "-C", str(checkout), "status", "--porcelain"])),
        "versions": {
            "dokimi": sh(["uv", "run", "--quiet", "--project", "<dokimi>/dokimi", "dokimi", "--version"]), "claude": sh(["claude", "--version"]),
            "codex": sh(["codex", "--version"]), "docker": sh(["docker", "version", "--format", "{{.Server.Version}}"]),
            "python": platform.python_version(),
            "dokimi_git_sha": sh(["git", "-C", "<dokimi>/dokimi", "rev-parse", "HEAD"]),
        },
        "docker_context": sh(["docker", "context", "show"]),
        "host": {"os": platform.platform(), "machine": platform.machine()},
        "env_names_set": sorted(k for k in os.environ if k.startswith(("DOKIMI", "CLAUDE", "CODEX", "ANTHROPIC", "OPENAI", "DOCKER"))),
    }
    (run / "meta.json").write_text(json.dumps(meta, indent=1))
    with open(run / "stdout.log", "w") as so, open(run / "stderr.log", "w") as se:
        p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        ts = [threading.Thread(target=pump, args=(p.stdout, so, sys.stdout)),
              threading.Thread(target=pump, args=(p.stderr, se, sys.stderr))]
        [t.start() for t in ts]; rc = p.wait(); [t.join() for t in ts]
    end = dt.datetime.now(dt.timezone.utc)
    err = (run / "stderr.log").read_text().lower() + (run / "stdout.log").read_text()[-4000:].lower()
    meta.update({"ended_utc": end.isoformat(), "duration_s": round((end - start).total_seconds(), 1),
                 "exit_code": rc, "stopped_on_limit": bool(LIMIT_RE.search(err))})
    (run / "meta.json").write_text(json.dumps(meta, indent=1))
    files = [{"path": str(f.relative_to(run)), "bytes": f.stat().st_size, "sha256": sha256(f)}
             for f in sorted(run.rglob("*")) if f.is_file() and f.name not in ("files.json", "REPORT.md")]
    (run / "files.json").write_text(json.dumps(files, indent=1))
    tpl = (ROOT / "_tools" / "RUN_REPORT_TEMPLATE.md").read_text()
    (run / "REPORT.md").write_text(tpl.format(**{
        "repo": a.repo, "step": a.step, "sha": meta["repo_sha"], "start": meta["started_utc"],
        "duration": meta["duration_s"], "exit": rc, "limit": meta["stopped_on_limit"],
        "command": meta["command_shell"], "dokimi": meta["versions"]["dokimi"],
        "claude": meta["versions"]["claude"], "codex": meta["versions"]["codex"],
        "expected": a.expect_calls, "nfiles": len(files), "note": a.note or "-"}))
    print(f"\n[labrun] {run}  exit={rc}  {meta['duration_s']}s  limit={meta['stopped_on_limit']}")
    sys.exit(rc)


if __name__ == "__main__":
    main()
