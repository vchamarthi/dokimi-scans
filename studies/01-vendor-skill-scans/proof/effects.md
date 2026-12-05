# Replay on the same vendor commits

The baseline column uses the original main revision. The replay changes Dokimi and keeps the vendor trees fixed. Counts include catalog findings, inspect findings and non-passing guidance claims. Changes in warning counts are not independent bugs fixed. Static eval, optional file-pattern messages, format receipts and similarity suggestions are excluded from this comparison.

Replay revisions: 4dcb4d341e2c91b457bfb9b3483520ff87ee7a38.

| Repository | Before | After | Change by check |
|---|---:|---:|---|
| NVIDIA/skills | 2671 | 2224 | bundle-file-unchecked -2, bundle-file-unreferenced -438, checks.test.runner-unknown -1, description-no-when -1, install-unpinned -1, path-escapes-skill -1, path-missing -3 |
| amd/skills | 64 | 41 | bundle-file-unreferenced -23, checks.test.runner-unknown -1, checks.typecheck.missing +1 |
| anthropics/skills | 104 | 104 |  |
| cloudflare/skills | 44 | 42 | checks.test.runner-unknown -1, checks.typecheck.missing +1, path-missing -1, pipe-to-shell -1 |
| cursor/plugins | 272 | 272 |  |
| github/lever | 138 | 120 | description-no-when -5, path-missing -13 |
| google-gemini/gemini-skills | 18 | 18 |  |
| huggingface/skills | 28 | 26 | checks.test.runner-unknown -1, checks.typecheck.missing +1, repo scan fail -1, repo scan unresolved -1 |
| microsoft/typescript-skills | 9 | 7 | install-unpinned -1, path-escapes-skill -1 |
| openai/plugins | 1383 | 1345 | bundle-file-unchecked -1, bundle-file-unreferenced -7, description-no-when -4, hidden-unicode -2, install-unpinned -3, legacy-model-id -1, link-missing -9, path-escapes-skill -2, path-missing -9 |
| openai/skills | 92 | 91 | hidden-unicode -1 |
| stripe/ai | 118 | 118 | checks.test.runner-unknown -1, checks.typecheck.missing +1 |
| supabase/agent-skills | 11 | 11 |  |
| vercel-labs/agent-skills | 84 | 83 | checks.typecheck.missing -1 |

The replay produced 5,036 comparable occurrences before and 4,502 after. Finding five previously unidentified test runners also exposed the existing low-confidence type-check inventory note in AMD, Cloudflare, Hugging Face and Stripe. It reports that no configured type check was found. This is an informational change, not four newly confirmed vendor defects. Vercel’s actual TypeScript config cleared its prior missing-type-check note.

The signed replay ran at `4dcb4d341`. After lint fixes and a switch to the repository’s safe YAML parser, all 14 inspections were repeated at fork head `2a48be950`. Every inspection payload matched the signed replay exactly once the run ID was removed. The later changes do not touch the other five command paths. [Final inspection receipts](final-inspect/commands.json) [Launcher receipt](launchers/signed-replay/run-receipt.json)
