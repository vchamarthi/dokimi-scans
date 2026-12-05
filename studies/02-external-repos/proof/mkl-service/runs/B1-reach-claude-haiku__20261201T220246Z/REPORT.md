# Run report: mkl-service / B1-reach-claude-haiku

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `d67114a970dc83430861f899bb9b3d00dd0db543` |
| Started (UTC) | 2026-12-01T22:02:46.447979+00:00 |
| Duration | 39.5 s |
| Exit code | 0 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | 11 |
| Files captured | 26 (see files.json) |
| Note | - |

Command:
```
uv run --quiet --project <dokimi>/dokimi dokimi repo reach <checkouts>/mkl-service --model haiku --harness <lab>/_tools/profiles/claude-code.yaml --out-dir <lab>/mkl-service/runs/B1-reach-claude-haiku__20261201T220246Z/out
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** Which guidance files does Claude Code load, per start folder and after a file read?

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_OAUTH_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
- Scenarios: 11; files: 7
- Cells: loaded 23, truncated 0, not loaded 54, error 0
- Dokimi-reported cost: $0.0197 (subscription estimate)

| File | cwd=. | cwd=.github | cwd=conda-recipe | cwd=examples | cwd=mkl | cwd=mkl/tests | read=.github | read=conda-recipe | read=examples | read=mkl | read=mkl/tests |
|---|---|---|---|---|---|---|---|---|---|---|---|
| .github/AGENTS.md | . | L | . | . | . | . | L | . | . | . | . |
| .github/copilot-instructions.md | . | . | . | . | . | . | . | . | . | . | . |
| AGENTS.md | L | L | L | L | L | L | L | L | L | L | L |
| conda-recipe/AGENTS.md | . | . | L | . | . | . | . | L | . | . | . |
| examples/AGENTS.md | . | . | . | L | . | . | . | . | L | . | . |
| mkl/AGENTS.md | . | . | . | . | L | L | . | . | . | L | L |
| mkl/tests/AGENTS.md | . | . | . | . | . | L | . | . | . | . | L |

**Validity (auto):**
- Exit code 0; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: 0
- Expected model calls: 11

**Outcome:** 23 loaded / 54 not / 0 T (T = marker copy errors, B-004)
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

## Outcome (filled by hand)
VALID. 11 scenarios, 77 file x scenario cells: 23 loaded, 54 not loaded, 0 errors. Reported cost $0.0197 (subscription).
- Root AGENTS.md loads in every scenario (no CLAUDE.md in the repo, so Claude Code falls back to AGENTS.md, as documented).
- Each nested AGENTS.md loads only when the session starts in that folder or below, or after the agent reads a file there.
- .github/copilot-instructions.md never loads in Claude Code (expected; it is a Copilot file).
- No surprises against the documented rules. Conclusion: every mkl-service guidance file reaches Claude Code when it is relevant; no change needed for Claude.
