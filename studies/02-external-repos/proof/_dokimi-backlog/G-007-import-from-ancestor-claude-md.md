# G-007 reach does not model the external-import approval (gap)

**Seen:** uxl-skills with `@AGENTS.md` in CLAUDE.md: AGENTS.md loads from the repo root, not when the session starts in `.github/`. Cause, per Claude Code docs: a file outside the working directory is an external import and loads only after a one-time per-project approval; Dokimi's fresh config dir never has it, so reach reports "not loaded" where a real user would see a prompt and then load it.
**Evidence:** uxl-skills/runs/B1b-*, B1c-* (with provenance note); code.claude.com/docs/en/memory.
**Fix:** a new cell class `held` (held for approval) when the file is an external import, decided from the profile's rules and the paths; plus `--approve-external-imports` that pre-seeds the approval in the per-run config so both states are measured. Note it in the profile's declared notes.
**Test:** fixture with an ancestor CLAUDE.md importing a sibling file; scenario cwd in a subfolder; assert `held` without the flag and `loaded` with it.
