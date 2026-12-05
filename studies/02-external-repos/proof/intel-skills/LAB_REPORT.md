# Lab report: intel-skills

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: intel/skills; pinned `5a1bc2ae67aedcbda2b7be9ec44f84d5b218e35d` (2026-11-30T11:06:55-08:00)
- Tracked files 391; test files 62; CI workflows 10
- Commits since 2026-09-01: 102; AI-credited: 0
- Guidance files: 35 (344314 bytes); reach runs per harness: None
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| C1-routing-lexical | [C1-routing-lexical__20261202T010502Z](runs/C1-routing-lexical__20261202T010502Z/REPORT.md) | see report | - | 0 | lexical floor computed |
| C2-routing-haiku-reps3 | [C2-routing-haiku-reps3__20261202T010506Z](runs/C2-routing-haiku-reps3__20261202T010506Z/REPORT.md) | see report | - | 0 | 74% correct |
| C3-trigger-probe-sonnet-turns10 | [C3-trigger-probe-sonnet-turns10__20261202T011045Z](runs/C3-trigger-probe-sonnet-turns10__20261202T011045Z/REPORT.md) | see report | 45 | 0 | recall 0.705, misroute 0.205 (ok) |
| C4-novelty-triage-haiku-dpnp-quickstart | [C4-novelty-triage-haiku-dpnp-quickstart__20261202T011311Z](runs/C4-novelty-triage-haiku-dpnp-quickstart__20261202T011311Z/REPORT.md) | see report | 106 | 0 | added: 0.24 (lenient) / 0.52 (strict) |
| C4-novelty-triage-haiku-mkl-extension-advisor | [C4-novelty-triage-haiku-mkl-extension-advisor__20261202T011601Z](runs/C4-novelty-triage-haiku-mkl-extension-advisor__20261202T011601Z/REPORT.md) | see report | 106 | 0 | added: 0.68 (lenient) / 0.76 (strict) |
| C4-novelty-triage-haiku-sglang-xpu-run | [C4-novelty-triage-haiku-sglang-xpu-run__20261202T011924Z](runs/C4-novelty-triage-haiku-sglang-xpu-run__20261202T011924Z/REPORT.md) | see report | 106 | 0 | added: 0.48 (lenient) / 0.84 (strict) |
| C5-routing-haiku-reps3-after-dpnp-boundaries | [C5-routing-haiku-reps3-after-dpnp-boundaries__20261202T183120Z](runs/C5-routing-haiku-reps3-after-dpnp-boundaries__20261202T183120Z/REPORT.md) | see report | 132 | 0 | 76% correct |
| C5a-routing-haiku-reps3-fork-main-before | [C5a-routing-haiku-reps3-fork-main-before__20261202T183209Z](runs/C5a-routing-haiku-reps3-fork-main-before__20261202T183209Z/REPORT.md) | see report | 132 | 0 | 74% correct |

Phase reports:
- [PHASE-C-skills](PHASE-C-skills.md)
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | 70% of eval requests load the right skill (Sonnet) | C3 | medium (1 rep) | - |
| 2 | ai-inference-deploy umbrella loses requests to specific skills | C2, C3 | high | boundary or acceptable alternatives |
| 3 | dpnp quickstart / troubleshooting / memory overlap | C2, C3 | high | boundary sentences |
| 4 | 23 of 35 skills have no evals | inputs | high | add trigger evals |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
