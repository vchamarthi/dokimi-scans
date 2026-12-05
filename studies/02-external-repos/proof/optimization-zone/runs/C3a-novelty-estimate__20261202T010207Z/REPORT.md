# Run report: optimization-zone / C3a-novelty-estimate

## 1. Identity (filled automatically)
| Field | Value |
|---|---|
| Repo commit | `1e772a445fd09dfdf22dd1f8e891887ad1905959` |
| Started (UTC) | 2026-12-02T01:02:07.153080+00:00 |
| Duration | 5.0 s |
| Exit code | 0 |
| Stopped on a usage/rate limit | False |
| Dokimi / Claude Code / Codex | dokimi 0.2.0 / 2.1.333 (Claude Code) / codex-cli 0.171.0 |
| Model calls expected | None |
| Files captured | 3 (see files.json) |
| Note | - |

Command:
```
<lab>/_tools/dok skill novelty analyze --artifact skill:<checkouts>/optimization-zone/software/vllm/skill --tier triage --model haiku --provider claude-cli --judge-model sonnet --judge-provider claude-cli --extract-model sonnet --extract-provider claude-cli --dry-run --out-dir <lab>/optimization-zone/runs/C3a-novelty-estimate__20261202T010207Z/out
```

## 2. Question this run answers
<!-- auto:begin -->
**Question:** See the step note.

**Setup (from meta.json):** command above; model and flags as in the command; Docker context `local`; env names set: ANTHROPIC_BASE_URL, CLAUDECODE, CLAUDE_AGENT_SDK_MCP_NO_PREFIX, CLAUDE_AGENT_SDK_VERSION, CLAUDE_AUTOCOMPACT_PCT_OVERRIDE, CLAUDE_CODE_ACCOUNT_UUID, CLAUDE_CODE_CHILD_NOTES_DIR, CLAUDE_CODE_CHILD_SESSION, CLAUDE_CODE_DESKTOP_APP_VERSION, CLAUDE_CODE_DISABLE_CRON, CLAUDE_CODE_DISABLE_TERMINAL_TITLE, CLAUDE_CODE_EAGER_FLUSH, CLAUDE_CODE_EMIT_STARTUP_TIMING, CLAUDE_CODE_EMIT_TOOL_USE_SUMMARIES, CLAUDE_CODE_ENABLE_ASK_USER_QUESTION_TOOL, CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING, CLAUDE_CODE_ENTRYPOINT, CLAUDE_CODE_EXECPATH, CLAUDE_CODE_HOST_SESSION_ID, CLAUDE_CODE_HOST_SHORT_TEMP_DIRS, CLAUDE_CODE_MESSAGING_SOCKET, CLAUDE_CODE_MESSAGING_TOKEN, CLAUDE_CODE_OAUTH_TOKEN, CLAUDE_CODE_ORGANIZATION_UUID, CLAUDE_CODE_SDK_HAS_HOST_AUTH_REFRESH, CLAUDE_CODE_SESSION_ATTENDED, CLAUDE_CODE_SESSION_ID, CLAUDE_CODE_SIMPLE, CLAUDE_CODE_STARTUP_FAILURE_RESULTS, CLAUDE_CODE_TERMINAL_MCP_TOOLS, CLAUDE_CODE_USER_EMAIL, CLAUDE_EFFORT, CLAUDE_PID, CLAUDE_PLUGIN_DATA, CLAUDE_PREVIEW_CLASSIFIER_FLOOR, CODEX_COMPANION_SESSION_ID, CODEX_COMPANION_TRANSCRIPT_PATH.
Isolation: Dokimi's own (scratch HOME and config dir, temp workspace, allowlisted env).

**Raw results:**
```
erer": 50,
      "judge": 50
    },
    "expected_calls": 106
  },
  "tier": {
    "name": "triage",
    "forfeits": [
      "`added` is a rate over the sample of extracted atoms the cap kept, not over every atom: usable as a sign, not as a figure, and not comparable with another artifact's; pass --all-atoms for the full sweep",
      "atoms are not checked against the spans they were extracted from, so `faithfulness` is empty and distortion is unbounded",
      "no shortening candidates are scored, so nothing here says what could be cut",
      "no paraphrase probe, so a `redundant` verdict is unprotected against the model matching the artifact's own wording",
      "no reversal probe, so planted-inversion resistance is unmeasured",
      "atoms are not checked against the spans cited for them, so no span colour is confirmed",
      "content categories are not judged, so `harmful_conflicting` is unmeasured -- the one category that can make an artifact worse than nothing"
    ],
    "overrides": {}
  },
  "caveat": "forfeits assume the atom cap is reached; the run recomputes them from the atoms it extracts",
  "expected_usd": null,
  "usd_by_role": null,
  "least_sure_role": null
}
```

**Validity (auto):**
- Exit code 0; stopped on a limit: False
- Repo tree dirty at start: False
- Errored cells: None
- Expected model calls: not stated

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
