# Vercel

Snapshot of [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb) at `5a37a6329fbad3666c3207392a6a7c0110e92efb` on the default branch, `main`.

The checkout contains nine skills. Four frontmatter names add a vercel- prefix absent from their directory names. The discovery publisher builds the download name from frontmatter. The published Agent Skills format requires the directory and declared name to match. Installation failure would require a client test. [Agent Skills specification](https://agentskills.io/specification#name-field) [Source](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/scripts/build-discovery-index.mjs#L121-L141)

The root CLAUDE.md is a tracked symlink to AGENTS.md. Compiled guidance within skill directories is separate. [Source](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/AGENTS.md#L11-L28)

See `source-inventory.json` for tracked skill paths, body hashes, and symlink targets.

## Independent source checks

The React build package includes a strict TypeScript compiler configuration and TypeScript sources. Its build script uses tsx. A source inspection can identify the available configuration without claiming that CI checks types. [Evidence 1](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/tsconfig.json#L2-L15) [Evidence 2](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/package.json#L25-L29)

## Baseline verdicts

Thirty-eight confirmed occurrences include 30 broken links in compiled guides, four source name mismatches, and four installation instructions without an exact version. Six false alarms and two uncertain npx invocations appear in the ledger. [Verdicts](verdicts.json)

Three broken links are in the React best-practices guide and 27 in the React View Transitions guide. Every flagged target is absent relative to the compiled file, and every intended file exists in its skill. The generator or compilation process preserved paths appropriate to the individual source documents. For example, the first guide links to ./async-defer-await.md even though its rule is under rules/. The View Transitions guide links to css-recipes.md even though it is under references/. [skills/react-best-practices/AGENTS.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/AGENTS.md#L114-L117) · [skills/react-best-practices/rules/async-defer-await.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/rules/async-defer-await.md) · [skills/react-view-transitions/AGENTS.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-view-transitions/AGENTS.md#L366) · [skills/react-view-transitions/references/css-recipes.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-view-transitions/references/css-recipes.md)

The 37 unresolved source claims are naming examples, dependencies, sample component names, an external settings URL, or installed SDK paths. They were not failed links. The budget warning concerns five nested AGENTS.md files under the default Claude profile. Several skills explicitly direct the reader to open their compiled guide. No live loading was tested.

### Dokimi backlog

- Three orphan-file warnings overlook filename stems in the quick-reference lists, alongside examples demonstrating the rules directory and .md extension. Recognize a unique stem when the skill shows how to construct the path. [skills/react-best-practices/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/SKILL.md#L125-L138) · [skills/react-native-skills/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-native-skills/SKILL.md#L57-L63) · [skills/composition-patterns/SKILL.md](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/composition-patterns/SKILL.md#L58-L78)
- The Optimize warning recommends removal of JavaScript helper modules imported by shipped scripts. Follow static relative imports, or restrict the “unused” advice to files whose dependency graph was checked. [skills/vercel-optimize/scripts/gate-investigations.mjs](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/vercel-optimize/scripts/gate-investigations.mjs#L7-L10) · [skills/vercel-optimize/scripts/render-report.mjs](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/vercel-optimize/scripts/render-report.mjs#L7-L9)
- The inspector overlooks both the strict TypeScript project and the custom rule validator. Standard tsconfig discovery removes the former warning in the after-run at f2fe6c0e3. Custom validator discovery remains open. [packages/react-best-practices-build/tsconfig.json](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/tsconfig.json#L2-L14) · [packages/react-best-practices-build/src/validate.ts](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/src/validate.ts#L21-L36) · [.github/workflows/react-best-practices-ci.yml](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/.github/workflows/react-best-practices-ci.yml#L27-L35)

Strict catalog check and static catalog eval both returned 1. Repo scan reported the broken links with exit 0 because no failure gate was requested. [Commands](commands.json)

## Fixes on the scan branch

Commit `426d67642` added recognition of a TypeScript project configuration as type-check tooling. The compiled Markdown links are vendor findings and remain in the baseline ledger. See [the replay receipts](../effects.md) for measured changes.
