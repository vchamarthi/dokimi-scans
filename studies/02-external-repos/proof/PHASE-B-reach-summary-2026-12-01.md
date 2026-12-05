# Phase B, Claude Code reach (Haiku), 1 Dec 2026

Measured with Dokimi (intel/dokimi main, pinned), Claude Code 2.1.333, model haiku. Codex skipped (G-002).

| Repo | Guidance files | Scenarios | Result |
|---|---|---|---|
| mkl-service | 7 | 11 | All load where relevant. Copilot file never reaches Claude (expected). |
| mkl_umath | 9 | 15 | All load where relevant. 3 "truncated" cells are marker copy errors (B-004). |
| mkl_fft | 10 | 17 | All load where relevant. 5 "truncated" = model inserted a space in a marker. |
| mkl_random | 10 | 17 | All load where relevant. 1 false "truncated". |
| dpnp | 9 | 17 | All load where relevant. 2 false "truncated". |
| scikit-learn-intelex | 10 | 19 | All load where relevant. 2 false "truncated" (copy errors). |
| oneDAL | 12 | 23 | All load where relevant. 8 false "truncated" (marker copy errors). |
| uxl-skills | 4 | 5 | **Real finding:** CLAUDE.md says "read AGENTS.md" but does not import it, so AGENTS.md (the canonical file) never loads in Claude Code. With `@AGENTS.md` added it loads (from a subfolder only after Claude Code's one-time approval of outside-folder imports). |

Every repo with nested AGENTS.md files is laid out well for Claude Code: each folder's file loads when work starts there or touches a file there.
Usage: 131 Haiku calls (B1 runs plus the uxl-skills patched run); Dokimi-reported cost $0.21 (subscription estimate).
