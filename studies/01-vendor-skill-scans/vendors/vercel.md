<!-- Built from proof/. Do not edit by hand. -->
# Vercel: `vercel-labs/agent-skills`

**Broken links in compiled guides, each with an obvious fix.**

Scanned commit: [`5a37a6329fba`](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb) on `main` · scanned 2 December 2026 · 9 skill files · 6 free commands in 6 seconds · 0 model calls

Vercel builds a single compiled guide (`AGENTS.md`) for some skills from many small rule files. The links in the compiled guide kept the paths that only work from the original rule files.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 38 | 6 | 2 | 70 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `link` | 30 | 0 | 0 |
| `install-unpinned` | 4 | 0 | 2 |
| `bundle-file-unreferenced` | 0 | 4 | 0 |
| `name-mismatch` | 4 | 0 | 0 |
| `checks.lint.missing` | 0 | 1 | 0 |
| `checks.typecheck.missing` | 0 | 1 | 0 |

## What Dokimi found

- **3 broken links in the React best-practices guide.** The guide links to `./async-defer-await.md`, but the file is in the `rules/` folder ([actual file](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/rules/async-defer-await.md)).
  *Why it matters:* The guide's cross-references do not work, even though the content exists one folder down.
  Source: [`skills/react-best-practices/AGENTS.md`](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/AGENTS.md#L116)
- **27 broken links in the React View Transitions guide.** The guide links to `css-recipes.md`, but the file is under `references/` ([actual file](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-view-transitions/references/css-recipes.md)).
  *Why it matters:* Same cause: the build step copied links without adjusting the folder.
  Source: [`skills/react-view-transitions/AGENTS.md`](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-view-transitions/AGENTS.md#L366)
- **4 skills whose declared name differs from their folder.** The folder `react-best-practices` declares the name `vercel-react-best-practices`.
  *Why it matters:* The open Agent Skills format requires the two to match.
  Source: [`skills/react-best-practices/SKILL.md`](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices/SKILL.md#L2)
- **4 install commands without a fixed version.** For example, the deploy skill installs the Vercel CLI globally with no version.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/deploy-to-vercel/SKILL.md`](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/deploy-to-vercel/SKILL.md#L141)

## Where Dokimi was wrong

- **4 "unused file" warnings.** Dokimi suggested removing helper modules that other shipped scripts import, and rule files that the skill lists by name without the `.md` ending.
  Source: [`skills/vercel-optimize/SKILL.md`](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/vercel-optimize/SKILL.md) · [Import](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/vercel-optimize/scripts/gate-investigations.mjs#L7-L10)
- **"No type checking" warning.** The repository has a strict TypeScript configuration in a sub-package. Dokimi did not look there.
  Source: [tsconfig.json](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/tsconfig.json#L2-L15)
- **"No lint check" warning.** A custom validator checks the rule documents in CI. Dokimi does not recognize custom validators.
  Source: [Validator](https://github.com/vercel-labs/agent-skills/blob/5a37a6329fbad3666c3207392a6a7c0110e92efb/packages/react-best-practices-build/src/validate.ts#L21-L36)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 84 to 83 (-1). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `checks.typecheck.missing` | -1 |

## Proof

- [Proof folder](../proof/vercel-labs__agent-skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/vercel-labs__agent-skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/vercel-labs__agent-skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/vercel-labs__agent-skills/commands.json) with exit codes and timings.
