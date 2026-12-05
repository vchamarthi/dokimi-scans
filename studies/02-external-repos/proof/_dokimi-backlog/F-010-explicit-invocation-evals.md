# F-010 Flag evals that name their skill, and derive implicit variants (feature)

**Seen:** all 33 uxl-skills eval prompts start "Use $<skill> to ...". Such a set scores the skill's content but never whether it triggers; trigger-probe with the name removed gave 27% (Haiku).
**Design:** `catalog check` / `eval check`: warn "N of M eval prompts name their skill; they test explicit invocation only". `eval triggers derive` writes a QuerySet with the name and lead-in stripped (the lab did this in 10 lines), ready for trigger-probe and routing.
**Test:** fixture evals.json with and without names; assert the warning count and derived texts.
