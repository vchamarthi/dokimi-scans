# F-015 `arms run --reps N` with a noise floor (feature)

**Seen:** arms run has no repeat flag; the lab ran the same 16 questions three times as separate runs and pooled by hand. A 3-question smoke showed docs -6.7 points, which one repeat cannot separate from noise.
**Design:** `--reps N` reruns answers (and judging) N times, reports per-arm mean, per-question agreement and a paired delta with a sign test or bootstrap interval, as `catalog routing --reps` already does.
**Test:** stub provider with scripted scores; assert mean, interval and agreement.

**More evidence (Phase E, oneDNN/oneTBB):** single reps reported "significant" deltas that the 3-rep pool does not support: oneDNN rep1 docs -5.6 (p 0.025, significant) while reps 2-3 were -0.5 and -2.0; oneTBB rep2 docs +5.8 (p 0.035, significant) while rep3 was -1.6. A per-run significance flag on one rep is misleading without --reps.
