# Catalog static evaluation

Static checks: **fail**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 44 of 44 rows (43 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 1 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| aspnet-core | True | pass | no_tasks | 0 |
| chatgpt-apps | True | pass | no_tasks | 0 |
| cli-creator | True | pass | no_tasks | 0 |
| cloudflare-deploy | True | pass | no_tasks | 0 |
| define-goal | True | pass | no_tasks | 0 |
| figma | True | pass | no_tasks | 0 |
| figma-code-connect-components | True | pass | no_tasks | 0 |
| figma-create-design-system-rules | True | pass | no_tasks | 0 |
| figma-create-new-file | True | pass | no_tasks | 0 |
| figma-generate-design | True | pass | no_tasks | 0 |
| figma-generate-library | True | pass | no_tasks | 0 |
| figma-implement-design | True | pass | no_tasks | 0 |
| figma-use | True | pass | no_tasks | 0 |
| gh-address-comments | True | pass | no_tasks | 0 |
| gh-fix-ci | True | pass | no_tasks | 0 |
| hatch-pet | True | pass | no_tasks | 0 |
| imagegen | True | pass | no_tasks | 0 |
| jupyter-notebook | True | pass | no_tasks | 0 |
| linear | True | pass | no_tasks | 0 |
| migrate-to-codex | True | pass | no_tasks | 0 |
| netlify-deploy | True | pass | no_tasks | 0 |
| notion-knowledge-capture | True | pass | no_tasks | 0 |
| notion-meeting-intelligence | True | pass | no_tasks | 0 |
| notion-research-documentation | True | pass | no_tasks | 0 |
| notion-spec-to-implementation | True | pass | no_tasks | 0 |
| openai-docs | True | pass | no_tasks | 0 |
| openai-docs | True | fail | no_tasks | 0 |
| pdf | True | pass | no_tasks | 0 |
| playwright | True | pass | no_tasks | 0 |
| playwright-interactive | True | pass | no_tasks | 0 |
| plugin-creator | True | pass | no_tasks | 0 |
| render-deploy | True | pass | no_tasks | 0 |
| screenshot | True | pass | no_tasks | 0 |
| security-best-practices | True | pass | no_tasks | 0 |
| security-ownership-map | True | pass | no_tasks | 0 |
| security-threat-model | True | pass | no_tasks | 0 |
| sentry | True | pass | no_tasks | 0 |
| skill-creator | True | pass | no_tasks | 0 |
| skill-installer | True | pass | no_tasks | 0 |
| speech | True | pass | no_tasks | 0 |
| transcribe | True | pass | no_tasks | 0 |
| vercel-deploy | True | pass | no_tasks | 0 |
| winui-app | True | pass | no_tasks | 0 |
| yeet | True | pass | no_tasks | 0 |

- cloudflare-deploy: install-unpinned: 34 installs name no version (npx wrangler, npm ai-gateway-provider, npm ai, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- cloudflare-deploy: legacy-model-id: references/agents-sdk/README.md line 36: model ID 'gpt-4' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/agents-sdk/api.md line 16: model ID 'gpt-4' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/agents-sdk/gotchas.md line 26: model ID 'gpt-4' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/agents-sdk/patterns.md line 16: model ID 'gpt-4' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/ai-gateway/README.md line 53: model ID 'claude-sonnet-4-5' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/ai-gateway/features.md line 80: model ID 'claude-sonnet-4-5' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/ai-gateway/features.md line 81: model ID 'gemini-2.0-flash' is retired by google on 2026-06-01; if this text calls the model, use gemini-3.6-flash (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/ai-gateway/sdk-integration.md line 28: model ID 'claude-sonnet-4-5' is deprecated by anthropic, retires 2026-11-30; if this text calls the model, use claude-sonnet-5-5 (the vendor's replacement; check it is still served)

- cloudflare-deploy: legacy-model-id: references/workers-ai/gotchas.md line 110: model ID 'gpt-3.5-turbo' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-terra (the vendor's replacement; check it is still served)

- cloudflare-deploy: pipe-to-shell: a download is piped into a shell or interpreter in references/sandbox/patterns.md (line 40); save the file, read it, then run it

- figma-code-connect-components: bundle-file-unreferenced: 2 of 2 bundled scripts and documents are never named in SKILL.md or a document it names (references/mapping-checklist.md, scripts/normalize_node_id.py); no document names them. Name each one where it is used, or remove it

- figma-code-connect-components: link-escapes-skill: link '../figma-generate-design/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-code-connect-components: link-escapes-skill: link '../figma-implement-design/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-code-connect-components: link-escapes-skill: link '../figma-use/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-create-design-system-rules: body-too-large: SKILL.md body is 532 lines and about 4459 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- figma-create-design-system-rules: bundle-file-unreferenced: 2 of 2 bundled scripts and documents are never named in SKILL.md or a document it names (references/rule-template.md, scripts/check_agents_md.sh); no document names them. Name each one where it is used, or remove it

- figma-generate-design: link-escapes-skill: link '../figma-code-connect-components/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-implement-design/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/SKILL.md#6-error-recovery--self-correction' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/component-patterns.md#overriding-text-in-a-component-instance' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/component-patterns.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/effect-style-patterns.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/gotchas.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/text-style-patterns.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-design: link-escapes-skill: link '../figma-use/references/variable-patterns.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-generate-library: hidden-unicode: references/naming-conventions.md line 216: U+FE0F VARIATION SELECTOR-16 can hide text from a reader; remove it

- figma-implement-design: link-escapes-skill: link '../figma-code-connect-components/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-implement-design: link-escapes-skill: link '../figma-create-design-system-rules/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-implement-design: link-escapes-skill: link '../figma-generate-design/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-implement-design: link-escapes-skill: link '../figma-use/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- figma-use: link-escapes-skill: link '../figma-generate-design/SKILL.md' points outside the skill directory; it breaks when the skill is installed alone

- gh-address-comments: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- gh-address-comments: script-lint: bundled-script lint: ruff 2 (S603 x1, S101 x1)

- gh-fix-ci: script-lint: bundled-script lint: ruff 5 (S607 x3, S603 x2)

- hatch-pet: body-too-large: SKILL.md body is 534 lines and about 9169 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- hatch-pet: bundle-file-unreferenced: 2 of 11 bundled scripts and documents are never named in SKILL.md or a document it names (references/codex-pet-contract.md, references/qa-rubric.md); no document names them. Name each one where it is used, or remove it

- hatch-pet: path-missing: 'references/canonical-base.png' (in 'references/canonical-base.png') names no file in the skill directory; add the file or fix the path

- imagegen: install-unpinned: 5 installs name no version (pip openai, pip pillow, pip if, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- imagegen: legacy-model-id: references/image-api.md line 8: model ID 'gpt-image-1' is retired by openai on 2026-10-23; if this text calls the model, use gpt-image-2.5-sunburst or gpt-image-2.5-flare (the vendor's replacement; check it is still served)

- imagegen: legacy-model-id: scripts/image_gen.py line 132: model ID 'gpt-image-1' is retired by openai on 2026-10-23; if this text calls the model, use gpt-image-2.5-sunburst or gpt-image-2.5-flare (the vendor's replacement; check it is still served)

- imagegen: script-lint: bundled-script lint: ruff 2 (S110 x2)

- jupyter-notebook: install-unpinned: 2 installs name no version (pip jupyterlab, pip ipykernel); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- migrate-to-codex: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- migrate-to-codex: permission-bypass-flag: references/differences.md names a flag or mode that turns off the agent's permission prompts (line 59); say what it may run unprompted, or drop it

- netlify-deploy: install-unpinned: 1 install name no version (npx netlify); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- openai-docs: legacy-model-id: references/latest-model.md line 16: model ID 'gpt-4.1-nano' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-luna (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/latest-model.md line 18: model ID 'gpt-5.1-codex-mini' is retired by openai on 2026-07-23; if this text calls the model, use gpt-5.6-terra (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/latest-model.md line 28: model ID 'sora-2' is retired by openai on 2026-09-24; the vendor names no replacement (see https://developers.openai.com/api/docs/deprecations)

- openai-docs: legacy-model-id: references/latest-model.md line 29: model ID 'sora-2-pro' is retired by openai on 2026-09-24; the vendor names no replacement (see https://developers.openai.com/api/docs/deprecations)

- openai-docs: legacy-model-id: references/upgrade-guide.md line 33: model ID 'o1' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/upgrade-guide.md line 33: model ID 'o4-mini' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-terra (the vendor's replacement; check it is still served)

- openai-docs: mirror-drift: SKILL.md differs from skills/.system/openai-docs (the same skill name in another path); the copies may have drifted apart

- openai-docs: name-conflict: name 'openai-docs' is also used by skills/.system/openai-docs, with different content; `skill routing --against` (or `catalog routing ROOT`) leaves this name out of the field until one is renamed or removed

- openai-docs: duplicate-skill: duplicate skill identity

- openai-docs: legacy-model-id: references/latest-model.md line 16: model ID 'gpt-4.1-nano' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-luna (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/latest-model.md line 18: model ID 'gpt-5.1-codex-mini' is retired by openai on 2026-07-23; if this text calls the model, use gpt-5.6-terra (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/latest-model.md line 27: model ID 'sora-2' is retired by openai on 2026-09-24; the vendor names no replacement (see https://developers.openai.com/api/docs/deprecations)

- openai-docs: legacy-model-id: references/latest-model.md line 28: model ID 'sora-2-pro' is retired by openai on 2026-09-24; the vendor names no replacement (see https://developers.openai.com/api/docs/deprecations)

- openai-docs: legacy-model-id: references/upgrade-guide.md line 33: model ID 'o1' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-sol (the vendor's replacement; check it is still served)

- openai-docs: legacy-model-id: references/upgrade-guide.md line 33: model ID 'o4-mini' is retired by openai on 2026-10-23; if this text calls the model, use gpt-5.6-terra (the vendor's replacement; check it is still served)

- openai-docs: mirror-drift: SKILL.md differs from skills/.curated/openai-docs (the same skill name in another path); the copies may have drifted apart

- openai-docs: name-conflict: name 'openai-docs' is also used by skills/.curated/openai-docs, with different content; `skill routing --against` (or `catalog routing ROOT`) leaves this name out of the field until one is renamed or removed

- pdf: install-unpinned: 3 installs name no version (pip reportlab, pip pdfplumber, pip pypdf); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- playwright: install-unpinned: 2 installs name no version (npm @playwright/cli, npx @playwright/cli); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- playwright-interactive: body-too-large: SKILL.md body is 688 lines and about 7890 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- playwright-interactive: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- playwright-interactive: install-unpinned: 3 installs name no version (npm playwright, npx playwright, npm electron); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- render-deploy: install-unpinned: 1 install name no version (npx prisma); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- render-deploy: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 111); save the file, read it, then run it

- screenshot: script-lint: bundled-script lint: ruff 8 (S607 x4, S603 x4)

- security-ownership-map: bundle-file-unreferenced: 1 of 5 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/build_ownership_map.py); no document names them. Name each one where it is used, or remove it

- security-ownership-map: install-unpinned: 1 install name no version (pip networkx); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- security-ownership-map: script-lint: bundled-script lint: ruff 5 (S603 x3, S101 x2)

- sentry: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 18); save the file, read it, then run it

- skill-creator: path-missing: 'assets/font.ttf' (in 'assets/font.ttf') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'assets/logo.png' (in 'assets/logo.png') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'assets/slides.pptx' (in 'assets/slides.pptx') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'references/api_docs.md' (in 'references/api_docs.md') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'references/finance.md' (in 'references/finance.md') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'references/mnda.md' (in 'references/mnda.md') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'references/policies.md' (in 'references/policies.md') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'references/schema.md' (in 'references/schema.md') names no file in the skill directory; add the file or fix the path

- skill-creator: path-missing: 'scripts/rotate_pdf.py' (in 'scripts/rotate_pdf.py') names no file in the skill directory; add the file or fix the path

- skill-installer: bundle-file-unreferenced: 1 of 3 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/github_utils.py); no document names them. Name each one where it is used, or remove it

- skill-installer: script-lint: bundled-script lint: ruff 3 (S310 x2, S603 x1)

- speech: install-unpinned: 1 install name no version (pip openai); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- transcribe: install-unpinned: 1 install name no version (pip openai); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)
