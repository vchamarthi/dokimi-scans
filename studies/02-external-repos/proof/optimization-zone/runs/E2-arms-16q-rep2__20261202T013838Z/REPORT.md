# Run report: optimization-zone / E2-arms-16q-rep2

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `1e772a445fd09dfdf22dd1f8e891887ad1905959` |
| Started (UTC) | 2026-12-02T01:38:38.560716+00:00 |
| Duration | 190.4 s |
| Exit code | 0 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | 64 |
| Files captured | 5 (see files.json) |
| Note | - |

Command:
```
<lab>/_tools/dok arms run --product 'NumPy, scikit-learn and XGBoost on Intel Xeon' --questions <lab>/optimization-zone/inputs/questions-16.json --arm baseline,docs:local:<lab>/optimization-zone/inputs/docs-pyml --model haiku --provider claude-cli --judge --judge-model sonnet --judge-provider claude-cli --out <lab>/optimization-zone/runs/E2-arms-16q-rep2__20261202T013838Z/arms.json --out-md <lab>/optimization-zone/runs/E2-arms-16q-rep2__20261202T013838Z/arms.md
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** See the step note.

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_OAUTH_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
```
Loaded 16 questions from <lab>/optimization-zone/inputs/questions-16.json
Arms: baseline, docs
Model: claude-cli/haiku, harness: arms-runner
Plugins: none (sha256:e3b0c44298fc1c149afbf4c8996fb924)
Running 2 arms over 16 questions (arms: baseline, docs)
[1/16] q_003 OK
[2/16] q_001 OK
[3/16] q_004 OK
[4/16] q_002 OK
[5/16] q_005 OK
[6/16] q_006 OK
[7/16] q_008 OK
[8/16] q_007 OK
[9/16] q_009 OK
[10/16] q_011 OK
[11/16] q_010 OK
[12/16] q_012 OK
[13/16] q_013 OK
[14/16] q_014 OK
[15/16] q_015 OK
[16/16] q_016 OK
Judging arms...
OK Saved arms comparison: <lab>/optimization-zone/runs/E2-arms-16q-rep2__20261202T013838Z/arms.json
OK Saved arms report:     <lab>/optimization-zone/runs/E2-arms-16q-rep2__20261202T013838Z/arms.md

Summary (avg aggregate):
  baseline                 76.7
  docs                     77.1 (delta +0.4)
```

**Validity (auto):**
- Exit code 0; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: None
- Expected model calls: 64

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
