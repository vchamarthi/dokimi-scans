# Catalog static evaluation

Static checks: **pass**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 6 of 6 rows (6 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| typescript-build-references | True | pass | no_tasks | 0 |
| typescript-project-setup | True | pass | no_tasks | 0 |
| typescript-publish-types | True | pass | no_tasks | 0 |
| typescript-report-issue | True | pass | no_tasks | 0 |
| typescript-strict | True | pass | no_tasks | 0 |
| typescript-update | True | pass | no_tasks | 0 |

- typescript-build-references: install-unpinned: 1 install name no version (npx @monorepo-utils/workspaces-to-typescript-project-references); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- typescript-build-references: path-escapes-skill: '../' points outside the skill directory; it breaks when the skill is installed alone

- typescript-project-setup: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- typescript-project-setup: install-unpinned: 2 installs name no version (npm typescript, npm @types/node); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- typescript-publish-types: body-too-large: SKILL.md body is 420 lines and about 6157 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- typescript-publish-types: install-unpinned: 2 installs name no version (npx publint, npx @arethetypeswrong/cli); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- typescript-strict: install-unpinned: 1 install name no version (npx tsc); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- typescript-update: install-unpinned: 5 installs name no version (npx tsc6, npx patch-package, npx tsc, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)
