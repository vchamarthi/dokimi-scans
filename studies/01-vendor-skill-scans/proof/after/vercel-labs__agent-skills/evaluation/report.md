# Catalog static evaluation

Static checks: **fail**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 9 of 9 rows (9 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| deploy-to-vercel | True | pass | no_tasks | 0 |
| vercel-cli-with-tokens | True | pass | no_tasks | 0 |
| vercel-composition-patterns | True | fail | no_tasks | 0 |
| vercel-optimize | True | pass | no_tasks | 0 |
| vercel-react-best-practices | True | fail | no_tasks | 0 |
| vercel-react-native-skills | True | fail | no_tasks | 0 |
| vercel-react-view-transitions | True | fail | no_tasks | 0 |
| web-design-guidelines | True | pass | no_tasks | 0 |
| writing-guidelines | True | pass | no_tasks | 0 |

- deploy-to-vercel: install-unpinned: 2 installs name no version (npm vercel, npx vercel); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-cli-with-tokens: install-unpinned: 1 install name no version (npm vercel); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-composition-patterns: bundle-file-unreferenced: 6 of 8 bundled scripts and documents are never named in SKILL.md or a document it names (rules/architecture-compound-components.md, rules/patterns-children-over-render-props.md, rules/patterns-explicit-variants.md, ...); no document names them. Name each one where it is used, or remove it

- vercel-composition-patterns: name-mismatch: name 'vercel-composition-patterns' is not the directory name 'composition-patterns'; rename the directory to 'vercel-composition-patterns' or set name to 'composition-patterns'

- vercel-optimize: bundle-file-unreferenced: 70 of 148 bundled scripts and documents are never named in SKILL.md or a document it names (lib/auth-route.mjs, lib/cost-coverage.mjs, lib/dedup-recs.mjs, ...); no document names them. Name each one where it is used, or remove it

- vercel-optimize: install-unpinned: 2 installs name no version (npx skills, npm vercel); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-react-best-practices: bundle-file-unreferenced: 65 of 70 bundled scripts and documents are never named in SKILL.md or a document it names (rules/advanced-effect-event-deps.md, rules/advanced-event-handler-refs.md, rules/advanced-init-once.md, ...); no document names them. Name each one where it is used, or remove it

- vercel-react-best-practices: install-unpinned: 1 install name no version (npx svgo); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-react-best-practices: name-mismatch: name 'vercel-react-best-practices' is not the directory name 'react-best-practices'; rename the directory to 'vercel-react-best-practices' or set name to 'react-best-practices'

- vercel-react-native-skills: bundle-file-unreferenced: 34 of 36 bundled scripts and documents are never named in SKILL.md or a document it names (rules/animation-derived-value.md, rules/animation-gesture-detector-press.md, rules/design-system-compound-components.md, ...); no document names them. Name each one where it is used, or remove it

- vercel-react-native-skills: install-unpinned: 1 install name no version (npx expo); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-react-native-skills: name-mismatch: name 'vercel-react-native-skills' is not the directory name 'react-native-skills'; rename the directory to 'vercel-react-native-skills' or set name to 'react-native-skills'

- vercel-react-view-transitions: install-unpinned: 1 install name no version (npx skills); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- vercel-react-view-transitions: name-mismatch: name 'vercel-react-view-transitions' is not the directory name 'react-view-transitions'; rename the directory to 'vercel-react-view-transitions' or set name to 'react-view-transitions'
