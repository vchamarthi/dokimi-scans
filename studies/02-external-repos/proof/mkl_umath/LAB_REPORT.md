# Lab report: mkl_umath

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: IntelPython/mkl_umath; pinned `755fbb2f73679653d70c76372e4085d6d30a870d` (2026-11-29T11:47:12+01:00)
- Tracked files 89; test files 7; CI workflows 8
- Commits since 2026-09-01: 137; AI-credited: 0
- Guidance files: 9 (16551 bytes); reach runs per harness: 15
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| B1-reach-claude-haiku | [B1-reach-claude-haiku__20261201T221633Z](runs/B1-reach-claude-haiku__20261201T221633Z/REPORT.md) | see report | - | 0 | 30 loaded / 102 not / 3 T (T = marker copy errors, B-004) |
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | All 9 guidance files reach Claude Code when relevant | B1 | high | none needed |
| 2 | 3 'truncated' cells are Dokimi marker copy errors | B1 traces | high | Dokimi B-004 |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
