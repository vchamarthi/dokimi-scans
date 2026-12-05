# Lab report: mkl-service

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: IntelPython/mkl-service; pinned `d67114a970dc83430861f899bb9b3d00dd0db543` (2026-11-28T12:22:01+01:00)
- Tracked files 53; test files 5; CI workflows 10
- Commits since 2026-09-01: 129; AI-credited: 0
- Guidance files: 7 (28034 bytes); reach runs per harness: 11
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| B0-reach-smoke | [B0-reach-smoke__20261201T214149Z](runs/B0-reach-smoke__20261201T214149Z/REPORT.md) | see report | 1 | 1 | all cells errored (hand notes) |
| B0-reach-smoke | [B0-reach-smoke__20261201T214204Z](runs/B0-reach-smoke__20261201T214204Z/REPORT.md) | see report | 1 | 1 | all cells errored (hand notes) |
| B0-reach-smoke | [B0-reach-smoke__20261201T220217Z](runs/B0-reach-smoke__20261201T220217Z/REPORT.md) | see report | 1 | 1 | all cells errored (hand notes) |
| B0-reach-smoke | [B0-reach-smoke__20261201T220237Z](runs/B0-reach-smoke__20261201T220237Z/REPORT.md) | see report | 1 | 0 | 1 loaded / 6 not / 0 T (T = marker copy errors, B-004) (hand notes) |
| B1-reach-claude-haiku | [B1-reach-claude-haiku__20261201T220246Z](runs/B1-reach-claude-haiku__20261201T220246Z/REPORT.md) | see report | 11 | 0 | 23 loaded / 54 not / 0 T (T = marker copy errors, B-004) (hand notes) |
| B2-reach-codex | [B2-reach-codex__20261201T220325Z](runs/B2-reach-codex__20261201T220325Z/REPORT.md) | see report | 11 | 1 | all cells errored (hand notes) |
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | All 7 guidance files reach Claude Code when relevant | B1 run | high | none needed |
| 2 | Copilot instructions never reach Claude (expected) | B1 | high | check overlap with AGENTS.md |
| 3 | Codex not measured (subscription login not usable, G-002) | B2 | - | later |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
