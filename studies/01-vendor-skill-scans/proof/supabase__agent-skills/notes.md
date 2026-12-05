# Supabase

Snapshot of [supabase/agent-skills](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7) at `c9be0e931b7930f7d02126d04774d904c381e7d7` on the default branch, `main`.

Two skills cover the platform and PostgreSQL practices. The Claude marketplace registers both explicitly. The root CLAUDE.md is a tracked symlink to AGENTS.md. [Source](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.claude-plugin/marketplace.json#L11-L26)

The documented pnpm test command is declared in package.json. The CI workflow selects its sanity test script and obtains Node’s version from the tracked root .node-version file. [Source](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.github/workflows/ci.yml#L17-L30)

See `source-inventory.json` for tracked skill paths, body hashes, and symlink targets.

## Independent source checks

The prerequisites contain a broken Markdown link to the Node version file on a contributor’s own machine. CI reads the tracked file by its portable relative name. [Evidence 1](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/AGENTS.md#L7-L11) [Evidence 2](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/.github/workflows/ci.yml#L18-L21)

## Baseline verdicts

One confirmed broken link, zero false alarms, and zero uncertain findings. The contributor’s absolute link prevents the prerequisite from opening for other readers. The linked root file is the one CI reads. The unresolved index.json is an asset built at release time. [Verdicts](verdicts.json) · [scripts/build-release.ts](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/scripts/build-release.ts)

The Postgres skill names two example files, gives eight prefix categories, and asks readers to resolve the remaining rules using that convention. The checker correctly reports that individual filenames are absent, but the number is weak evidence of a navigation problem. Removing the other rules would damage the guide. The default budget check treats the root symlink as one document. Both skills lack a Dokimi task declaration in this static inventory; the vendor still has Vitest installation tests. [skills/supabase-postgres-best-practices/SKILL.md](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices/SKILL.md#L27-L47) · [test/sanity.test.ts](https://github.com/supabase/agent-skills/blob/c9be0e931b7930f7d02126d04774d904c381e7d7/test/sanity.test.ts#L89-L144)

All six commands returned zero. The repo scan ran in reporting mode without a failure gate. [Commands](commands.json)
