# Load AGENTS.md in Claude Code by importing it from CLAUDE.md

CLAUDE.md asks the agent to read AGENTS.md first, but Claude Code does not follow that sentence: when a CLAUDE.md is present it does not load AGENTS.md at all, so the canonical instructions never reach the session.

Measured with Dokimi (repo reach, Claude Code, Haiku):

| CLAUDE.md | AGENTS.md loaded at repo root |
|---|---|
| as now | no (5 of 5 start folders) |
| with `@AGENTS.md` | yes |

From a subfolder, Claude Code asks once to approve imports of files outside the working folder; after that it loads too.

Change: one line in CLAUDE.md (patch attached).
