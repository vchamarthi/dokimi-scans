# Catalog static evaluation

Static checks: **pass**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 24 of 24 rows (24 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| agents-sdk | True | pass | no_tasks | 0 |
| artifacts | True | pass | no_tasks | 0 |
| basin | True | pass | no_tasks | 0 |
| cf-cli | True | pass | no_tasks | 0 |
| cloudflare | True | pass | no_tasks | 0 |
| cloudflare-app-bootstrap | True | pass | no_tasks | 0 |
| cloudflare-email-service | True | pass | no_tasks | 0 |
| cloudflare-one | True | pass | no_tasks | 0 |
| cloudflare-one-migrations | True | pass | no_tasks | 0 |
| durable-objects | True | pass | no_tasks | 0 |
| flagship | True | pass | no_tasks | 0 |
| frameworks-on-cloudflare | True | pass | no_tasks | 0 |
| gateway-workers | True | pass | no_tasks | 0 |
| k2 | True | pass | no_tasks | 0 |
| nextjs-on-cloudflare | True | pass | no_tasks | 0 |
| sandbox-migrate-to-next | True | pass | no_tasks | 0 |
| sandbox-next | True | pass | no_tasks | 0 |
| sandbox-stable | True | pass | no_tasks | 0 |
| turnstile-spin | True | pass | no_tasks | 0 |
| web-perf | True | pass | no_tasks | 0 |
| workers-best-practices | True | pass | no_tasks | 0 |
| workers-development | True | pass | no_tasks | 0 |
| workers-profiling | True | pass | no_tasks | 0 |
| wrangler | True | pass | no_tasks | 0 |

- agents-sdk: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- agents-sdk: install-unpinned: 11 installs name no version (npm agents, npm @cloudflare/ai-chat, npm ai, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- artifacts: install-unpinned: 1 install name no version (npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- basin: install-unpinned: 1 install name no version (npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- cf-cli: install-unpinned: 2 installs name no version (npm cf, npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- cloudflare: body-too-large: SKILL.md body is 169 lines and about 8043 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- cloudflare: install-unpinned: 1 install name no version (npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- cloudflare: link-escapes-skill: link '../gateway-workers/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- cloudflare: link-escapes-skill: link '../nextjs-on-cloudflare/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- cloudflare: link-escapes-skill: link '../workers-profiling/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- cloudflare: path-missing: 'references/mcp.md' (in 'references/mcp.md') names no file in the skill directory; add the file or fix the path

- cloudflare-email-service: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- cloudflare-email-service: install-unpinned: 1 install name no version (npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- cloudflare-one: body-too-large: SKILL.md body is 198 lines and about 6538 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- cloudflare-one: link-escapes-skill: link '../gateway-workers/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- cloudflare-one-migrations: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- durable-objects: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- flagship: install-unpinned: 1 install name no version (npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- gateway-workers: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- gateway-workers: link-escapes-skill: link '../cloudflare-one/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- gateway-workers: link-escapes-skill: link '../cloudflare/SKILL.md#choose-the-cli' points outside the skill directory; it breaks when the skill is installed alone

- gateway-workers: link-escapes-skill: link '../workers-best-practices/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- nextjs-on-cloudflare: install-unpinned: 1 install name no version (npx skills); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- sandbox-migrate-to-next: description-near-duplicate: description overlaps skills/sandbox-next (word overlap 62%); the model may pick either

- sandbox-migrate-to-next: description-near-duplicate: description overlaps skills/sandbox-stable (word overlap 54%); the model may pick either

- sandbox-migrate-to-next: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- sandbox-migrate-to-next: install-unpinned: 2 installs name no version (npm @cloudflare/sandbox, npx wrangler); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- sandbox-next: description-near-duplicate: description overlaps skills/sandbox-migrate-to-next (word overlap 62%); the model may pick either

- sandbox-next: description-near-duplicate: description overlaps skills/sandbox-stable (word overlap 64%); the model may pick either

- sandbox-stable: description-near-duplicate: description overlaps skills/sandbox-migrate-to-next (word overlap 54%); the model may pick either

- sandbox-stable: description-near-duplicate: description overlaps skills/sandbox-next (word overlap 64%); the model may pick either

- sandbox-stable: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- turnstile-spin: body-too-large: SKILL.md body is 335 lines and about 7168 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- turnstile-spin: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- turnstile-spin: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 259); save the file, read it, then run it

- turnstile-spin: script-lint: bundled-script lint: ruff 2 (S603 x1, S607 x1)

- web-perf: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- workers-profiling: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- wrangler: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone
