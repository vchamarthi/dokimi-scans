# Catalog static evaluation

Static checks: **pass**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 4 of 4 rows (4 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| gemini-api-cli | True | pass | no_tasks | 0 |
| gemini-api-dev | True | pass | no_tasks | 0 |
| gemini-live-api-dev | True | pass | no_tasks | 0 |
| gemini-omni-flash-api | True | pass | no_tasks | 0 |

- gemini-api-cli: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 16); save the file, read it, then run it

- gemini-api-dev: body-too-large: SKILL.md body is 501 lines and about 6029 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- gemini-api-dev: install-unpinned: 2 installs name no version (pip google-genai, npm @google/genai); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- gemini-api-dev: legacy-model-id: references/migration.md line 21: model ID 'gemini-omni-flash-preview' is retired by google on 2026-10-22; if this text calls the model, use gemini-omni-1.2-flash (the vendor's replacement; check it is still served)

- gemini-api-dev: legacy-model-id: references/migration.md line 53: model ID 'gemini-2.0-flash' is retired by google on 2026-06-01; if this text calls the model, use gemini-3.6-flash (the vendor's replacement; check it is still served)

- gemini-api-dev: legacy-model-id: references/migration.md line 54: model ID 'gemini-2.0-flash-lite' is retired by google on 2026-06-01; if this text calls the model, use gemini-3.1-flash-lite (the vendor's replacement; check it is still served)

- gemini-api-dev: legacy-model-id: references/migration.md line 71: model ID 'gemini-2.0-flash-live-001' is retired by google on 2025-12-09; if this text calls the model, use gemini-3.8-live (the vendor's replacement; check it is still served)

- gemini-live-api-dev: install-unpinned: 2 installs name no version (pip google-genai, npm @google/genai); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- gemini-live-api-dev: legacy-model-id: SKILL.md line 38: model ID 'gemini-2.0-flash-live-001' is retired by google on 2025-12-09; if this text calls the model, use gemini-3.8-live (the vendor's replacement; check it is still served)

- gemini-live-api-dev: legacy-model-id: SKILL.md line 38: model ID 'gemini-live-2.5-flash-preview' is retired by google on 2025-12-09; if this text calls the model, use gemini-3.8-live (the vendor's replacement; check it is still served)

- gemini-live-api-dev: legacy-model-id: references/migration.md line 22: model ID 'gemini-2.0-flash-live-001' is retired by google on 2025-12-09; if this text calls the model, use gemini-3.8-live (the vendor's replacement; check it is still served)

- gemini-live-api-dev: legacy-model-id: references/migration.md line 22: model ID 'gemini-live-2.5-flash-preview' is retired by google on 2025-12-09; if this text calls the model, use gemini-3.8-live (the vendor's replacement; check it is still served)

- gemini-omni-flash-api: body-too-large: SKILL.md body is 407 lines and about 6218 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- gemini-omni-flash-api: install-unpinned: 1 install name no version (pip google-genai); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- gemini-omni-flash-api: script-lint: bundled-script lint: ruff 7 (S603 x4, S607 x3)
