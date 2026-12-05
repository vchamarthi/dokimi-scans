# Run report: scikit-learn-intelex / B1-reach-claude-haiku

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `eb00a90399c210cc7854ca541d26f10f61ba7149` |
| Started (UTC) | 2026-12-01T22:20:26.219044+00:00 |
| Duration | 64.2 s |
| Exit code | 0 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | None |
| Files captured | 42 (see files.json) |
| Note | - |

Command:
```
uv run --quiet --project <dokimi>/dokimi dokimi repo reach <checkouts>/scikit-learn-intelex --model haiku --harness <lab>/_tools/profiles/claude-code.yaml --out-dir <lab>/scikit-learn-intelex/runs/B1-reach-claude-haiku__20261201T222026Z/out
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** Which guidance files does Claude Code load, per start folder and after a file read?

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_OAUTH_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
- Scenarios: 19; files: 10
- Cells: loaded 37, truncated 2, not loaded 151, error 0
- Dokimi-reported cost: $0.0312 (subscription estimate)

| File | cwd=. | cwd=.ci | cwd=daal4py | cwd=doc | cwd=examples | cwd=onedal | cwd=onedal/datatypes | cwd=sklearnex | cwd=src | cwd=tests | read=.ci | read=daal4py | read=doc | read=examples | read=onedal | read=onedal/datatypes | read=sklearnex | read=src | read=tests |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| .ci/AGENTS.md | . | L | . | . | . | . | . | . | . | . | L | . | . | . | . | . | . | . | . |
| AGENTS.md | L | L | L | T | L | L | L | L | L | T | L | L | L | L | L | L | L | L | L |
| daal4py/AGENTS.md | . | . | L | . | . | . | . | . | . | . | . | L | . | . | . | . | . | . | . |
| doc/AGENTS.md | . | . | . | L | . | . | . | . | . | . | . | . | L | . | . | . | . | . | . |
| examples/AGENTS.md | . | . | . | . | L | . | . | . | . | . | . | . | . | L | . | . | . | . | . |
| onedal/AGENTS.md | . | . | . | . | . | L | L | . | . | . | . | . | . | . | L | L | . | . | . |
| onedal/datatypes/AGENTS.md | . | . | . | . | . | . | L | . | . | . | . | . | . | . | . | L | . | . | . |
| sklearnex/AGENTS.md | . | . | . | . | . | . | . | L | . | . | . | . | . | . | . | . | L | . | . |
| src/AGENTS.md | . | . | . | . | . | . | . | . | L | . | . | . | . | . | . | . | . | L | . |
| tests/AGENTS.md | . | . | . | . | . | . | . | . | . | L | . | . | . | . | . | . | . | . | L |

**Validity (auto):**
- Exit code 0; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: 0
- Expected model calls: not stated

**Outcome:** 37 loaded / 151 not / 2 T (T = marker copy errors, B-004)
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
