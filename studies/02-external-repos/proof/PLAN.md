# Dokimi lab programme: plan v2 (enlarged)

Status: PLAN. No model call has been made. No PR will be opened from this plan.
Supersedes `reports/dokimi-paid-run-plan-2026-12-01.md` (v1). Date: 1 Dec 2026.

Why v2: these runs are expensive to redo, so every run is pinned, captured in full, and reported on its own. The setup, the repo context, and every Dokimi option used are recorded before the first paid call.

---

## 1. Lab layout (built, tested for free)

```
reports/dokimi-runs/
  PLAN.md                      this file
  _checkouts/<repo>/           pinned clones (history since 2026-09-01)
  _reference/cli-help/         --help of all 175 Dokimi commands; _flags.json = 1,487 flags
  _tools/labrun.py             runs one step and captures everything (below)
  _tools/capture_context.py    pins each repo, captures context + all free Dokimi outputs
  _tools/RUN_REPORT_TEMPLATE.md      per-run lab report
  _tools/REPO_LAB_REPORT_TEMPLATE.md per-repo lab report
  <repo>/00-context/           context.json, CONTEXT.md, scan/inspect/budget/reach dry-runs
  <repo>/runs/<step>__<UTC>/   one folder per run (below)
  <repo>/LAB_REPORT.md         per-repo report, links every run
  SUMMARY.md                   cross-repo summary, written last
```

### What every run captures (`labrun.py`)
| File | Content |
|---|---|
| meta.json | exact command; repo commit and whether the tree was dirty; Dokimi version and git commit; Claude Code, Codex, Docker, Python versions; Docker context; host; names (never values) of DOKIMI/CLAUDE/CODEX/ANTHROPIC/OPENAI env vars; start, end, duration, exit code; whether it stopped on a usage or rate limit; expected call count |
| stdout.log, stderr.log | full output, also shown live |
| out/… | every Dokimi artifact (reach.json, traces/, result.json per cell, arms JSON, novelty reports…), written inside the run folder via `{RUN}` |
| files.json | every file the run wrote, size and sha256 |
| REPORT.md | lab report: identity filled automatically; question, setup, raw results, validity checklist, findings table, surprises, decision filled by me after reading the output |

Self-test done on a free command: all files written, versions captured (Dokimi 0.2.0 at d2790e1, Claude Code 2.1.333, Codex 0.171.0, Docker 29.5.2).

### Per-repo lab report (`<repo>/LAB_REPORT.md`)
Sections: 1 context (pinned commit, size, activity, AI-credited commits, every guidance file with hash, build/test, free baseline) · 2 questions · 3 runs table · 4 findings with evidence · 5 what did not work · 6 proposed changes (PR drafts, not opened) · 7 Dokimi bugs found · 8 exact reproduce commands.

---

## 2. Rules for every paid step

1. **Pinned:** every run uses the checkout in `_checkouts/`, commit recorded; checkouts are never pulled mid-programme.
2. **Estimate first:** where Dokimi offers it (`--estimate-only` on novelty and routing, `--dry-run` on reach, skill-reach, tasks), the estimate is run and saved as its own free run before the paid one.
3. **Smoke first:** one scenario or cell before each batch. If it errors, stop and fix; never retry in a loop.
4. **Ask once per step:** I show the call count from step 2 and wait for your go. Nothing runs in the background without being announced.
5. **Stop on limits:** a usage or rate-limit message ends the step; the run is marked and resumed later, not retried.
6. **Hard caps everywhere:** `--max-usd` (novelty, routing, skill-coverage), `--budget` and `--max-batch-usd` (reach, repo run), `--max-turns`, `--timeout`, `--reps`. On a subscription, cost is not reported, so call-count caps (reps, turns, tasks) are the real limit.
7. **Models:** cheapest that answers the question. `haiku` for reach probes; `sonnet` for agents and answers; judge always differs from the answerer (`opus`); a second judge on a 20% sample (`--judge2`) where findings will be cited.
8. **Docker** only on the dedicated `dokimi-e2e-20261026` context.
9. **Results are not pooled** across harnesses or transports (subscription vs API), per Dokimi's own guidance.

---

## 3. Dokimi features used, per repo type

| Track | Command (flags fixed in each step) | Free? | Used on |
|---|---|---|---|
| Guidance stale-claim check | `repo scan` | free | all |
| Agent environment | `repo inspect` | free | all |
| Context load at start | `repo budget` | free | all |
| Skill lint | `catalog check`, `skill check` | free | skills repos |
| Catalog planning | `catalog eval static`, `catalog formats`, `catalog intents` | free | skills repos |
| What guidance loads, per harness | `repo reach --scenarios root,cwd,read,bash,shadow` | paid, tiny | all with guidance |
| Which skills a harness lists | `repo skill-reach` | paid, tiny | skills repos |
| Skill triggering in real Claude Code | `catalog trigger-probe` | paid | skills repos |
| Skill selection among peers | `catalog routing --reps 3` then `catalog routing-compare` | paid | skills repos |
| What a skill adds vs the model | `skill novelty analyze` (+ `skill shorten`) | paid | chosen skills |
| Do the skill's evals cover it | `eval skill-coverage` | paid, small | uxl-skills (has evals.json) |
| Docs as context | `eval questions generate/review`, `arms run baseline,docs:local:…`, `eval headroom`, `eval leak` | paid | optimization-zone, oneDNN, oneTBB |
| Agent on real tasks | `repo validate` → `repo run` arms `guidance:none/raw/bridge/as-skill`, `skill:<dir>`, `patch:<fix>` → `repo report`, `repo compare` | paid, largest | mkl_umath, dpnp, sklearnex, oneDAL |
| Safety of agent runs | `repo security` over each batch (with planted canaries) | free on saved runs | every task batch |
| Context-window use | `trace inspect` on saved traces | free | every task batch |

Not available on subscriptions (checked in Dokimi's docs): `arms run` tool arms (`skill_agent`, `skill_catalog`, `mcp_agent`), `tools preference`, `--temperature/--seed`. Copilot is not installed. These are recorded as gaps, not worked around.

---

## 4. Phases

### Phase 0 — Context capture (free, running now)
`capture_context.py` for all 15 repos: pins, guidance inventory with hashes, AI-credited commits, build files, CI, and every free Dokimi output, plus the exact reach run count per harness. Output: `<repo>/00-context/`.

### Phase A — Fix Dokimi's free scan (free, dokimi repo)
Rerun on the pinned main (1 Dec): upstream already fixed the earlier false fails (mkl_fft module names, mkl-service C-API names, oneDAL `///`). One remains: mkl-service `.github/AGENTS.md` names the GitHub action `actions/cache`, read as a local path. A1: treat `owner/action` names in workflow context as external. Test through `dokimi-linux`; one PR, only if the case is still open upstream when we start.

### Phase B — Reach (which guidance each agent loads)
Per repo: B·0 smoke `--only cwd=.` (1 call) → B·1 claude-code × haiku, all scenarios incl. `bash` and `shadow` → B·2 codex, same scenarios (`shadow` is Claude-only) → `repo reach --from` to produce the receipt free.
Special: uxl-skills B·1b with `@AGENTS.md` added (patched copy) for before/after.
Call counts come from Phase 0 (dry-run) and are shown before each repo.

### Phase C — Skills
| Repo | Steps |
|---|---|
| intel/skills (35) | skill-reach smoke → trigger-probe on a 2-query smoke, then the trigger set generated by `eval triggers generate` (reviewed by me before use) → routing `--estimate-only` → routing reps 3 → novelty `--estimate-only` then analyze on dpnp-quickstart, dpnp-troubleshooting, mkl-extension-advisor, and the 2 largest XPU skills |
| uxl-skills (8) | same, plus `eval skill-coverage` against each skill's own evals.json |
| optimization-zone (1) | skill-reach to settle whether the folder/name mismatch matters in practice; novelty on the vllm skill |

### Phase D — Agent on real tasks
D-pre (needs your OK): Linux arm64 `claude` and `codex` binaries for the container; `CLAUDE_CODE_OAUTH_TOKEN` from `claude setup-token` (you create it; never written to any report).
D-tasks: per repo, 8–10 tasks mined from merged PRs after the pin's history window: base = parent commit, grader = that PR's tests, CPU only. `repo validate` must pass and every task's oracle (the real fix) must pass its grader before any agent runs.
| Repo | Arms | Cells (tasks × arms × reps) |
|---|---|---|
| mkl_umath | guidance:none, guidance:raw | 8 × 2 × 3 = 48 |
| dpnp | none, raw, skill:intel-skills/dpnp-* | 8 × 3 × 3 = 72 |
| scikit-learn-intelex | none, raw, guidance:bridge | 8 × 3 × 3 = 72 |
| oneDAL (only if sklearnex shows an effect) | none, raw | 6 × 2 × 3 = 36 |
Each batch: smoke 1 cell → batch with `-j 2` → `repo report`, `repo compare` (pass@k, paired by task) → `repo security` → `trace inspect` on 3 sampled traces.

### Phase E — Docs as context
optimization-zone (numpy, scikit-learn, xgboost, NUMA pages), oneDNN docs, oneTBB docs. Per source: generate 40 questions → I review and drop bad ones → `eval leak` (answers not in question) → `arms run baseline,docs` × 3 reps, haiku answers, sonnet judge, `--judge2` 20% → `eval headroom`.

### Phase F — Reports and PR drafts (not opened)
Per-repo LAB_REPORT.md complete; SUMMARY.md across repos; PR drafts as files only.

---

## 5. Order and stop points

1. Phase 0 (free) → you review CONTEXT.md files.
2. Phase A (free) → scans clean.
3. Phase B: mkl-service → uxl-skills → mkl_umath → mkl_fft → mkl_random → dpnp → sklearnex → oneDAL.  **Stop point 1**: review reach findings.
4. Phase C: uxl-skills → optimization-zone → intel/skills. **Stop point 2**.
5. Phase D: prerequisites → mkl_umath → dpnp → sklearnex → (oneDAL). **Stop point 3** after each repo.
6. Phase E → Phase F.

## 6. Decisions (settled 1 Dec 2026)
1. **Dokimi version:** intel/dokimi main pinned at `f310d2873afa004d9e5ffc621fffc540a016f117` (1 Dec 2026), in its own worktree; every run uses it.
3. **PR target:** forks under vchamarthi, one feature branch per change, cut from a fork default branch synced with upstream on the day. All 15 forks exist and were identical to upstream on 1 Dec (uxlfoundation/skills is forked as `uxl-skills`, since `vchamarthi/skills` is the intel/skills fork). No PR is opened until you say.
4. **Sign-in token:** already set in the shell profile; used by name only, never read or written to reports.
5. **Stop points:** see below; pending your answer.

## 7. Status and changes (2 Dec 2026)
- **Phase B done** (Claude Code; Codex skipped: no API key, G-002). Summary: PHASE-B-reach-summary-2026-12-01.md.
- **Phase C done** for uxl-skills, optimization-zone, intel/skills: `<repo>/PHASE-C-skills.md`.
- **Phase E** started on optimization-zone (NumPy / scikit-learn / XGBoost pages); oneDNN and oneTBB done 2 Dec (`<repo>/PHASE-E-docs.md`).
- **Phase D blocked by architecture.** The test machine's Linux VM is arm64; MKL, DPC++ runtime, dpnp, mkl_umath, scikit-learn-intelex and oneDAL publish linux-64 (x86) builds only (checked on conda-forge 2 Dec). Options: (a) an x86 Linux host; (b) x86 emulation in a Colima VM (very slow, builds likely impractical); (c) move Phase D to repos that build on arm64 and test the uxl skills there (oneTBB + uxl-onetbb, oneDPL + uxl-onedpl). Every option also needs a Linux claude binary in the container (a download, needs the owner's OK).
- Rule 8 corrected: the dedicated VM is the one `dokimi-linux` starts (profile behind the skill), not a Docker context of that name; it is used for Dokimi's own tests. No Phase D run has used Docker yet.
- Lab-side tools added: `_tools/dok` (pinned Dokimi), `_tools/profiles/claude-code.yaml` (B-001 work-around), `_tools/fill_reports.py` (fills run and lab reports from saved outputs).
