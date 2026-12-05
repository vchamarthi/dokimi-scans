# Lab report: oneDAL

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: uxlfoundation/oneDAL; pinned `6d2983bd5f11c93dff3bf579a73eb7449e1191ae` (2026-12-01T16:30:01+01:00)
- Tracked files 4122; test files 344; CI workflows 20
- Commits since 2026-09-01: 205; AI-credited: 66
- Guidance files: 12 (42200 bytes); reach runs per harness: 23
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| B1-reach-claude-haiku | [B1-reach-claude-haiku__20261201T222130Z](runs/B1-reach-claude-haiku__20261201T222130Z/REPORT.md) | see report | - | 0 | 45 loaded / 223 not / 8 T (T = marker copy errors, B-004) |
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | All 12 guidance files reach Claude Code when relevant | B1 | high | none |
| 2 | 8 'truncated' root-file cells are Haiku copy errors | B1 traces | high | Dokimi B-004 |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
