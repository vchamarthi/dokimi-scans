# Catalog static evaluation

Static checks: **pass**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 2 of 2 rows (2 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| supabase | True | pass | no_tasks | 0 |
| supabase-postgres-best-practices | True | pass | no_tasks | 0 |

- supabase-postgres-best-practices: bundle-file-unreferenced: 29 of 31 bundled scripts and documents are never named in SKILL.md or a document it names (references/advanced-full-text-search.md, references/advanced-jsonb-indexing.md, references/conn-idle-timeout.md, ...); no document names them. Name each one where it is used, or remove it
