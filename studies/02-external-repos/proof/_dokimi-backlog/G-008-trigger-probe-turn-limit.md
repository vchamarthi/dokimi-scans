# G-008 trigger-probe default max-turns 3 silently halves recall (gap)

**Seen:** uxl-skills, Haiku: 23 of 33 runs hit 3 turns, 16 of them before any Skill call; recall 0.242. Same set at 10 turns: 1 hit, recall 0.273 (Sonnet 0.758 at 10).
**Evidence:** uxl-skills/runs/C3-* vs C3b-*.
**Fix:** status "suspect" (not "ok") when max_turns_no_load / runs > 10%, with the message "raise --max-turns"; default 8; print the hit counts in the human summary, not only in JSON.
**Test:** stub runs with N no-load hits; assert status and message.
