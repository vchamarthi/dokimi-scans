# Run report: optimization-zone / E4-leak

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `1e772a445fd09dfdf22dd1f8e891887ad1905959` |
| Started (UTC) | 2026-12-02T18:27:38.125273+00:00 |
| Duration | 2.0 s |
| Exit code | 3 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | 0 |
| Files captured | 4 (see files.json) |
| Note | docs folder as the 'skill'; generated questions.v2 have no grading blocks |

Command:
```
_tools/dok eval leak optimization-zone/inputs/docs-pyml optimization-zone/inputs/questions-16.json --out <lab>/optimization-zone/runs/E4-leak__20261202T182738Z/leak.json
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** See the step note.

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
```
not checked: question q_001 (no literal or judge check to compare), question q_002 (no literal or judge check to compare), question q_003 (no literal or judge check to compare), question q_004 (no literal or judge check to compare), question q_005 (no literal or judge check to compare), question q_006 (no literal or judge check to compare), question q_007 (no literal or judge check to compare), question q_008 (no literal or judge check to compare), question q_009 (no literal or judge check to compare), question q_010 (no literal or judge check to compare), question q_011 (no literal or judge check to compare), question q_012 (no literal or judge check to compare), question q_013 (no literal or judge check to compare), question q_014 (no literal or judge check to compare), question q_015 (no literal or judge check to compare), question q_016 (no literal or judge check to compare)
status inconclusive: 16 items, 0 checked, 0 flagged, 16 unchecked, 0 test items given to the proposer, 0 violations
Wrote leak artifact to <lab>/optimization-zone/runs/E4-leak__20261202T182738Z/leak.json
```

**Validity (auto):**
- Exit code 3; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: None
- Expected model calls: 0

**Outcome:** see report
<!-- auto:end -->
<!-- one sentence; copied from the plan step -->

## 3. Setup
- Harness, model, judge, reps, turns, budget flags:
- Arms / scenarios / tasks / query set (with file hashes):
- Isolation: workspace, HOME/config dir, settings sources, network:
- Deviations from the plan, and why:

## 4. Raw results
<!-- tables straight from the tool output; link the files -->

## 5. Validity checks
- [ ] Smoke cell passed before the batch
- [ ] Every scenario/cell answered (no silent errors, timeouts or limits)
- [ ] Results match the run's own summary file
- [ ] Repo commit unchanged during the run
- [ ] Spend/calls within the estimate (actual vs expected)

## 6. Findings
| # | Finding | Evidence (file:line or table row) | Confidence | Feeds PR? |
|---|---|---|---|---|

## 7. Surprises, failures, and Dokimi bugs seen

## 8. Decision
<!-- continue / rerun with change / stop; what the next step is -->
