# F-006 Explain each cell against the harness's declared rules (feature)

**Why:** the matrix shows what loaded, but the reader has to know Claude Code's rules to see what is surprising. In uxl-skills the useful finding (AGENTS.md never loads because CLAUDE.md exists and does not import it) needed manual reading.
**Design:** after the run, compare every cell with the profile's `declared` block (displacement, ancestors, lazy loading, imports) and print a short "Findings" list: expected-and-seen, expected-but-missing, unexpected. Add fix hints for known patterns: "CLAUDE.md mentions AGENTS.md but does not import it: add `@AGENTS.md`".
**Test:** fixture repos for each pattern; assert the finding text.
