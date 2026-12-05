# G-009 No usable spend cap on subscription providers (gap)

**Seen:** `eval skill-coverage --model claude-cli/sonnet --max-usd 1` stops after 1 call: "no price is known for sonnet". catalog routing on claude-cli reports "USD not known", while trigger-probe on the same login reports a cost. So a subscription user has no cap at all.
**Evidence:** uxl-skills/runs/C4-skill-coverage-smoke-onemath__*, C2-routing-haiku-reps3__*.
**Fix:** a provider-neutral `--max-calls N` (and `--max-tokens`) on every paid command; for claude-cli, take `total_cost_usd` from the CLI's own result, as trigger-probe already does, so --max-usd works there too; one shared price/usage path for all commands.
**Test:** stub provider without price: --max-calls stops at N; --max-usd uses the CLI-reported cost when present.
