# Run report: uxl-skills / B1b-reach-claude-with-at-import

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `` |
| Started (UTC) | 2026-12-01T22:23:07.168793+00:00 |
| Duration | 15.9 s |
| Exit code | 0 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | None |
| Files captured | 14 (see files.json) |
| Note | patched copy: CLAUDE.md imports @AGENTS.md |

Command:
```
uv run --quiet --project <dokimi>/dokimi dokimi repo reach <scratch>/uxl-skills-at-import --model haiku --harness <lab>/_tools/profiles/claude-code.yaml --out-dir <lab>/uxl-skills/runs/B1b-reach-claude-with-at-import__20261201T222307Z/out
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** Which guidance files does Claude Code load, per start folder and after a file read?

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_OAUTH_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
- Scenarios: 5; files: 4
- Cells: loaded 8, truncated 0, not loaded 12, error 0
- Dokimi-reported cost: $0.0058 (subscription estimate)

| File | cwd=. | cwd=.github | cwd=.github/instructions | read=.github | read=.github/instructions |
|---|---|---|---|---|---|
| .github/copilot-instructions.md | . | . | . | . | . |
| .github/instructions/uxl-skills.instructions.md | . | . | . | . | . |
| AGENTS.md | L | . | . | L | L |
| CLAUDE.md | L | L | L | L | L |

**Validity (auto):**
- Exit code 0; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: 0
- Expected model calls: not stated

**Outcome:** 8 loaded / 12 not / 0 T (T = marker copy errors, B-004)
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

## Provenance and outcome (filled by hand, 2 Dec)
- Recorded repo commit in meta.json is NOT this tree: LAB_REPOS pointed at a folder without a uxl-skills checkout. The tree was the pinned uxl-skills commit (136b885158) plus inputs/claude-md-import-agents.patch.
- With the import, AGENTS.md loads when the session starts at the repo root. From .github/ it does not, but that is the probe, not users: Claude Code holds imports of files outside the working directory until a one-time approval (documented on code.claude.com/docs/en/memory), and Dokimi's fresh config dir never approves. A real user gets the approval prompt once.
