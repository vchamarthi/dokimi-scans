# Lab report: uxl-skills

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: uxlfoundation/skills; pinned `136b88515861adb5ae9f0fef20df1f999cad9160` (2026-10-22T09:54:56-07:00)
- Tracked files 722; test files 120; CI workflows 4
- Commits since 2026-09-01: 9; AI-credited: 0
- Guidance files: 12 (37701 bytes); reach runs per harness: 5
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| B1-reach-claude-haiku | [B1-reach-claude-haiku__20261201T221617Z](runs/B1-reach-claude-haiku__20261201T221617Z/REPORT.md) | see report | - | 0 | 5 loaded / 15 not / 0 T (T = marker copy errors, B-004) |
| B1b-reach-claude-with-at-import | [B1b-reach-claude-with-at-import__20261201T222307Z](runs/B1b-reach-claude-with-at-import__20261201T222307Z/REPORT.md) | see report | - | 0 | 8 loaded / 12 not / 0 T (T = marker copy errors, B-004) (hand notes) |
| B1c-repeat-cwd-github | [B1c-repeat-cwd-github__20261201T222332Z](runs/B1c-repeat-cwd-github__20261201T222332Z/REPORT.md) | see report | - | 0 | 2 loaded / 6 not / 0 T (T = marker copy errors, B-004) (hand notes) |
| C1-routing-lexical | [C1-routing-lexical__20261202T004641Z](runs/C1-routing-lexical__20261202T004641Z/REPORT.md) | see report | - | 0 | lexical floor computed |
| C2-routing-haiku-reps3 | [C2-routing-haiku-reps3__20261202T004651Z](runs/C2-routing-haiku-reps3__20261202T004651Z/REPORT.md) | see report | 99 | 0 | 88% correct |
| C2a-routing-estimate | [C2a-routing-estimate__20261202T004642Z](runs/C2a-routing-estimate__20261202T004642Z/REPORT.md) | see report | - | 0 | see report |
| C3-trigger-probe-haiku | [C3-trigger-probe-haiku__20261202T005041Z](runs/C3-trigger-probe-haiku__20261202T005041Z/REPORT.md) | see report | 34 | 0 | recall 0.242, misroute 0.091 (ok) (hand notes) |
| C3b-trigger-probe-haiku-turns10 | [C3b-trigger-probe-haiku-turns10__20261202T005222Z](runs/C3b-trigger-probe-haiku-turns10__20261202T005222Z/REPORT.md) | see report | 34 | 0 | recall 0.273, misroute 0.061 (ok) |
| C3c-trigger-probe-sonnet-turns10 | [C3c-trigger-probe-sonnet-turns10__20261202T005518Z](runs/C3c-trigger-probe-sonnet-turns10__20261202T005518Z/REPORT.md) | see report | 34 | 0 | recall 0.758, misroute 0.182 (ok) |
| C4-skill-coverage-onemath | [C4-skill-coverage-onemath__20261202T005759Z](runs/C4-skill-coverage-onemath__20261202T005759Z/REPORT.md) | see report | - | 0 | 14/34 covered |
| C4-skill-coverage-smoke-onemath | [C4-skill-coverage-smoke-onemath__20261202T005745Z](runs/C4-skill-coverage-smoke-onemath__20261202T005745Z/REPORT.md) | see report | - | 1 | see report (hand notes) |
| C4-skill-coverage-uxl-oneccl | [C4-skill-coverage-uxl-oneccl__20261202T005820Z](runs/C4-skill-coverage-uxl-oneccl__20261202T005820Z/REPORT.md) | see report | - | 0 | 20/31 covered |
| C4-skill-coverage-uxl-onedal | [C4-skill-coverage-uxl-onedal__20261202T005835Z](runs/C4-skill-coverage-uxl-onedal__20261202T005835Z/REPORT.md) | see report | - | 0 | 15/31 covered |
| C4-skill-coverage-uxl-onednn | [C4-skill-coverage-uxl-onednn__20261202T005848Z](runs/C4-skill-coverage-uxl-onednn__20261202T005848Z/REPORT.md) | see report | - | 0 | 20/31 covered |
| C4-skill-coverage-uxl-onedpl | [C4-skill-coverage-uxl-onedpl__20261202T005903Z](runs/C4-skill-coverage-uxl-onedpl__20261202T005903Z/REPORT.md) | see report | - | 0 | 20/31 covered |
| C4-skill-coverage-uxl-onetbb | [C4-skill-coverage-uxl-onetbb__20261202T005916Z](runs/C4-skill-coverage-uxl-onetbb__20261202T005916Z/REPORT.md) | see report | - | 0 | 27/40 covered |
| C4-skill-coverage-uxl-performance-validation | [C4-skill-coverage-uxl-performance-validation__20261202T005935Z](runs/C4-skill-coverage-uxl-performance-validation__20261202T005935Z/REPORT.md) | see report | - | 0 | 23/33 covered |
| C4-skill-coverage-uxl-sycl-build-debug | [C4-skill-coverage-uxl-sycl-build-debug__20261202T005949Z](runs/C4-skill-coverage-uxl-sycl-build-debug__20261202T005949Z/REPORT.md) | see report | - | 0 | 19/33 covered |
| C5-routing-haiku-reps3-after-boundaries | [C5-routing-haiku-reps3-after-boundaries__20261202T182830Z](runs/C5-routing-haiku-reps3-after-boundaries__20261202T182830Z/REPORT.md) | see report | 99 | 0 | 89% correct |
| C5b-routing-haiku-reps3-container-only | [C5b-routing-haiku-reps3-container-only__20261202T183442Z](runs/C5b-routing-haiku-reps3-container-only__20261202T183442Z/REPORT.md) | see report | 99 | 0 | 94% correct |
| C6-trigger-probe-sonnet-turns10-branch | [C6-trigger-probe-sonnet-turns10-branch__20261202T190945Z](runs/C6-trigger-probe-sonnet-turns10-branch__20261202T190945Z/REPORT.md) | see report | 33 | 0 | recall 0.727, misroute 0.212 (ok) |

Phase reports:
- [PHASE-C-skills](PHASE-C-skills.md)
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | AGENTS.md (canonical) never loads in Claude Code: CLAUDE.md does not import it | B1, B1b | high | PR: add @AGENTS.md |
| 2 | Skills load on their own 27% (Haiku) / 76% (Sonnet) | C3b, C3c | medium (1 rep) | shorter 'Use when' descriptions |
| 3 | build-debug vs library skills overlap | C2, C3c | high | boundary sentences |
| 4 | All 33 evals name their skill: no trigger testing | inputs | high | implicit evals |
| 5 | 60% of skill requirements have an eval check | C4 | medium (model-mapped) | add checks |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
