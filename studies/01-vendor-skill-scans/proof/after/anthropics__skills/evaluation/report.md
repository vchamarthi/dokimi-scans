# Catalog static evaluation

Static checks: **fail**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 19 of 19 rows (19 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| academy-guide | True | pass | no_tasks | 0 |
| algorithmic-art | True | pass | no_tasks | 0 |
| brand-guidelines | True | pass | no_tasks | 0 |
| canvas-design | True | pass | no_tasks | 0 |
| claude-api | True | fail | no_tasks | 0 |
| discernment-nudge | True | pass | no_tasks | 0 |
| doc-coauthoring | True | pass | no_tasks | 0 |
| docx | True | pass | no_tasks | 0 |
| frontend-design | True | pass | no_tasks | 0 |
| internal-comms | True | pass | no_tasks | 0 |
| mcp-builder | True | pass | no_tasks | 0 |
| pdf | True | pass | no_tasks | 0 |
| pptx | True | pass | no_tasks | 0 |
| skill-creator | True | pass | no_tasks | 0 |
| slack-gif-creator | True | pass | no_tasks | 0 |
| theme-factory | True | pass | no_tasks | 0 |
| web-artifacts-builder | True | pass | no_tasks | 0 |
| webapp-testing | True | pass | no_tasks | 0 |
| xlsx | True | pass | no_tasks | 0 |

- canvas-design: bundle-file-unreferenced: 27 of 27 bundled scripts and documents are never named in SKILL.md or a document it names (canvas-fonts/ArsenalSC-OFL.txt, canvas-fonts/BigShoulders-OFL.txt, canvas-fonts/Boldonse-OFL.txt, ...); no document names them. Name each one where it is used, or remove it

- claude-api: body-too-large: SKILL.md body is 626 lines and about 27933 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- claude-api: description-too-long: description is 1068 characters; the limit is 1024; shorten it to 1024 characters or fewer

- claude-api: install-unpinned: 7 installs name no version (pip anthropic, npm @anthropic-ai/aws-sdk, npm @anthropic-ai/google-cloud-sdk, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- claude-api: legacy-model-id: SKILL.md line 16: model ID 'gpt-4' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: python/claude-api/sdk-upgrade.md line 157: model ID 'claude-2.1' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 199: model ID 'claude-mythos-preview' is deprecated by anthropic; if this text calls the model, use claude-mythos-5-1 (Project Glasswing) or claude-fable-5-1 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 226: model ID 'claude-sonnet-4-5-20250929' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 227: model ID 'claude-opus-4-1-20250805' is retired by anthropic on 2026-08-05; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 228: model ID 'claude-opus-4-20250514' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 229: model ID 'claude-sonnet-4-20250514' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 230: model ID 'claude-3-haiku-20240307' is retired by anthropic on 2026-04-20; if this text calls the model, use claude-haiku-4-5-20251001 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 231: model ID 'claude-3-7-sonnet-20250219' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 232: model ID 'claude-3-5-haiku-20241022' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-haiku-4-5-20251001 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 233: model ID 'claude-3-opus-20240229' is retired by anthropic on 2026-01-05; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 234: model ID 'claude-3-5-sonnet-20241022' is retired by anthropic on 2025-10-28; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 235: model ID 'claude-3-5-sonnet-20240620' is retired by anthropic on 2025-10-28; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 236: model ID 'claude-3-sonnet-20240229' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 237: model ID 'claude-2.0' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 237: model ID 'claude-2.1' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 518: model ID 'claude-opus-4-1' is retired by anthropic on 2026-08-05; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 519: model ID 'claude-opus-4-0' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 526: model ID 'claude-sonnet-4-5' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/model-migration.md line 527: model ID 'claude-sonnet-4-0' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 107: model ID 'claude-sonnet-4-5-20250929' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 108: model ID 'claude-opus-4-1-20250805' is retired by anthropic on 2026-08-05; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 109: model ID 'claude-sonnet-4-20250514' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 110: model ID 'claude-opus-4-20250514' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 111: model ID 'claude-3-haiku-20240307' is retired by anthropic on 2026-04-20; if this text calls the model, use claude-haiku-4-5-20251001 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 112: model ID 'claude-3-7-sonnet-20250219' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 113: model ID 'claude-3-5-haiku-20241022' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-haiku-4-5-20251001 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 114: model ID 'claude-3-opus-20240229' is retired by anthropic on 2026-01-05; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 115: model ID 'claude-3-5-sonnet-20241022' is retired by anthropic on 2025-10-28; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 116: model ID 'claude-3-5-sonnet-20240620' is retired by anthropic on 2025-10-28; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 117: model ID 'claude-3-sonnet-20240229' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 118: model ID 'claude-2.1' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 119: model ID 'claude-2.0' is retired by anthropic on 2025-07-21; if this text calls the model, use claude-opus-4-8 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/models.md line 82: model ID 'claude-mythos-preview' is deprecated by anthropic; if this text calls the model, use claude-mythos-5-1 (Project Glasswing) or claude-fable-5-1 (the vendor's replacement; check it is still served)

- claude-api: legacy-model-id: shared/prompt-audit.md line 125: model ID 'claude-sonnet-4-5' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- claude-api: script-lint: bundled-script lint: ruff 2 (S311 x1, S310 x1)

- docx: bundle-file-unreferenced: 7 of 12 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/office/helpers/pptx_chart.py, scripts/office/helpers/pptx_slide.py, scripts/office/helpers/pptx_theme.py, ...); no document names them. Name each one where it is used, or remove it

- docx: install-unpinned: 1 install name no version (npm docx); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- docx: script-lint: bundled-script lint: ruff 15 (S603 x4, S311 x3, S607 x2)

- mcp-builder: install-unpinned: 14 installs name no version (npx @modelcontextprotocol/codemod, npx @modelcontextprotocol/inspector, pip anthropic, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- mcp-builder: legacy-model-id: reference/evaluation.md line 488: model ID 'claude-3-7-sonnet-20250219' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- mcp-builder: legacy-model-id: scripts/evaluation.py line 223: model ID 'claude-3-7-sonnet-20250219' is retired by anthropic on 2026-02-19; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- mcp-builder: legacy-model-id: scripts/evaluation.py line 318: model ID 'claude-3-5-sonnet-20241022' is retired by anthropic on 2025-10-28; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- mcp-builder: script-lint: bundled-script lint: ruff 1 (S314 x1)

- pdf: bundle-file-unreferenced: 1 of 10 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/create_validation_image.py); no document names them. Name each one where it is used, or remove it

- pdf: install-unpinned: 2 installs name no version (pip pytesseract, pip pdf2image); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- pptx: body-too-large: SKILL.md body is 265 lines and about 6839 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- pptx: bundle-file-unreferenced: 7 of 14 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/office/helpers/pptx_chart.py, scripts/office/helpers/pptx_slide.py, scripts/office/helpers/pptx_theme.py, ...); no document names them. Name each one where it is used, or remove it

- pptx: install-unpinned: 5 installs name no version (npm pptxgenjs, npm react-icons, npm react, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- pptx: script-lint: bundled-script lint: ruff 13 (S603 x3, S110 x3, S101 x2)

- skill-creator: body-too-large: SKILL.md body is 480 lines and about 8156 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- skill-creator: legacy-model-id: references/schemas.md line 228: model ID 'claude-sonnet-4-20250514' is retired by anthropic on 2026-06-15; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- skill-creator: script-lint: bundled-script lint: ruff 4 (S603 x3, S607 x1)

- slack-gif-creator: bundle-file-unreferenced: 4 of 4 bundled scripts and documents are never named in SKILL.md or a document it names (core/easing.py, core/frame_composer.py, core/gif_builder.py, ...); no document names them. Name each one where it is used, or remove it

- slack-gif-creator: install-unpinned: 3 installs name no version (pip pillow, pip imageio, pip numpy); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- theme-factory: description-no-when: no recognized trigger phrase (e.g. 'use when ...'); check whether the description makes clear when to choose this skill

- web-artifacts-builder: install-unpinned: 51 installs name no version (pnpm parcel, pnpm @parcel/config-default, pnpm parcel-resolver-tspaths, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- webapp-testing: description-no-when: no recognized trigger phrase (e.g. 'use when ...'); check whether the description makes clear when to choose this skill

- webapp-testing: script-lint: bundled-script lint: ruff 3 (S108 x1, S602 x1, S603 x1)

- xlsx: bundle-file-unreferenced: 8 of 10 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/office/helpers/pptx_chart.py, scripts/office/helpers/pptx_slide.py, scripts/office/helpers/pptx_theme.py, ...); no document names them. Name each one where it is used, or remove it

- xlsx: script-lint: bundled-script lint: ruff 13 (S603 x3, S101 x2, S607 x2)
