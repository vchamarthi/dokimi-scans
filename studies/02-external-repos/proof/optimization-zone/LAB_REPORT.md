# Lab report: optimization-zone

Status: in progress. Last updated: 2026-12-01.

## 1. Repository context (from 00-context/, captured before any run)
- Upstream, pinned commit, date, licence, primary language
- Size: files, tracked lines, test files, CI workflows
- Activity (Sep 1 – pin): commits, PRs opened/merged, AI-credited commits
- Agent guidance: every AGENTS.md / CLAUDE.md / Copilot file with bytes and sha256; skills
- Build and test: how the repo builds, how tests run, what needs GPU or MKL
- Free Dokimi baseline: scan, inspect, budget (and catalog check for skills repos)


### Captured context
- Upstream: intel/optimization-zone; pinned `1e772a445fd09dfdf22dd1f8e891887ad1905959` (2026-12-01T10:21:06-08:00)
- Tracked files 136; test files 1; CI workflows 0
- Commits since 2026-09-01: 27; AI-credited: 0
- Guidance files: 1 (10242 bytes); reach runs per harness: None
- Details: [CONTEXT.md](00-context/CONTEXT.md)

## 2. Questions for this repo
| Q | Question | Phase/step | Why it matters to maintainers |
|---|---|---|---|

## 3. Runs (one row per run folder; details in each run's REPORT.md)
| Step | Run folder | Command summary | Calls (expected/actual) | Exit | Outcome |
|---|---|---|---|---|---|
<!-- auto:begin -->
| C1-trigger-as-shipped-folder-skill | [C1-trigger-as-shipped-folder-skill__20261202T010049Z](runs/C1-trigger-as-shipped-folder-skill__20261202T010049Z/REPORT.md) | see report | - | 1 | recall 1.0, misroute 0.0 (invalid: skill not listed) (hand notes) |
| C2-trigger-folder-renamed | [C2-trigger-folder-renamed__20261202T010121Z](runs/C2-trigger-folder-renamed__20261202T010121Z/REPORT.md) | see report | - | 0 | recall 1.0, misroute 0.0 (ok) |
| C3-novelty-triage-haiku | [C3-novelty-triage-haiku__20261202T010215Z](runs/C3-novelty-triage-haiku__20261202T010215Z/REPORT.md) | see report | 106 | 0 | added: 0.24 (lenient) / 0.72 (strict) |
| C3a-novelty-estimate | [C3a-novelty-estimate__20261202T010207Z](runs/C3a-novelty-estimate__20261202T010207Z/REPORT.md) | see report | - | 0 | see report |
| E1-questions-generate | [E1-questions-generate__20261202T013152Z](runs/E1-questions-generate__20261202T013152Z/REPORT.md) | see report | - | 0 | see report |
| E1b-questions-generate-descriptive-product | [E1b-questions-generate-descriptive-product__20261202T013246Z](runs/E1b-questions-generate-descriptive-product__20261202T013246Z/REPORT.md) | see report | - | 0 | see report |
| E2-arms-16q-rep1 | [E2-arms-16q-rep1__20261202T013507Z](runs/E2-arms-16q-rep1__20261202T013507Z/REPORT.md) | see report | 64 | 0 | see report |
| E2-arms-16q-rep2 | [E2-arms-16q-rep2__20261202T013838Z](runs/E2-arms-16q-rep2__20261202T013838Z/REPORT.md) | see report | 64 | 0 | see report |
| E2-arms-16q-rep3 | [E2-arms-16q-rep3__20261202T014149Z](runs/E2-arms-16q-rep3__20261202T014149Z/REPORT.md) | see report | 64 | 0 | see report |
| E2a-arms-smoke3 | [E2a-arms-smoke3__20261202T013341Z](runs/E2a-arms-smoke3__20261202T013341Z/REPORT.md) | see report | 12 | 0 | see report |
| E3-headroom | [E3-headroom__20261202T182728Z](runs/E3-headroom__20261202T182728Z/REPORT.md) | see report | 0 | 0 | see report |
| E4-leak | [E4-leak__20261202T182738Z](runs/E4-leak__20261202T182738Z/REPORT.md) | see report | 0 | 3 | see report |

Phase reports:
- [PHASE-C-skills](PHASE-C-skills.md)
- [PHASE-E-docs](PHASE-E-docs.md)
<!-- auto:end -->

## 4. Findings
| # | Finding | Evidence | Confidence | Action |
|---|---|---|---|---|
<!-- findings -->
| 1 | Skill loads 4/4 and stays out of 2 near-miss requests | C1, C2 | medium (1 rep) | none |
| 2 | Listed as '/skill' because of its folder name; collision risk for future skills | C1 | high | PR: rename folder |
| 3 | ~24% of probed statements new to Haiku | C3 | low (triage) | full run later |

## 5. What did not work, and why

## 6. Proposed changes to the repo (PR drafts, not opened)
| Change | Evidence | Draft file |
|---|---|---|

## 7. Dokimi issues found while testing this repo

## 8. Reproduce
Exact commands, in order, with the pinned commit.
