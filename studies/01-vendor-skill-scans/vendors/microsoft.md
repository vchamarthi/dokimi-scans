<!-- Built from proof/. Do not edit by hand. -->
# Microsoft: `microsoft/typescript-skills`

**A small catalog. All real findings are floating tool downloads.**

Scanned commit: [`479d4dd7022e`](https://github.com/microsoft/typescript-skills/tree/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80) on `main` · scanned 2 December 2026 · 6 skill files · 6 free commands in 4 seconds · 0 model calls

The plugin ships a handful of TypeScript skills. Its AGENTS.md separates the implemented skills from a stub.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 4 | 3 | 0 | 5 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 4 | 1 | 0 |
| `description-no-when` | 0 | 1 | 0 |
| `path-escapes-skill` | 0 | 1 | 0 |

## What Dokimi found

- **A checker fetched with `npx --yes` and no version.** The build-references guide runs a workspace checker through `npx --yes` with no version.
  *Why it matters:* `--yes` skips the prompt, and with no version the newest release runs.
  Source: [`plugins/typescript/skills/typescript-build-references/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-build-references/SKILL.md#L22)
- **New projects get whatever TypeScript is newest.** The setup guide asks for the latest TypeScript and installs Node types with no version.
  *Why it matters:* Two new projects set up a week apart can differ.
  Source: [`plugins/typescript/skills/typescript-project-setup/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-project-setup/SKILL.md#L10)
- **Publication checkers fetched with no version.** Both checkers run through `npx --yes` with no version.
  *Why it matters:* As above.
  Source: [`plugins/typescript/skills/typescript-publish-types/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-publish-types/SKILL.md#L264)
- **A patch tool fetched with no version.** The update guide runs `patch-package` through `npx -y` with no version.
  *Why it matters:* As above.
  Source: [`plugins/typescript/skills/typescript-update/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-update/SKILL.md#L36)

## Where Dokimi was wrong

- **A warning that reversed the guide's own advice.** The guide tells the reader not to download the compiler and to use the local one. Dokimi flagged the forbidden command as if it were recommended.
  Source: [`plugins/typescript/skills/typescript-strict/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-strict/SKILL.md#L13)
- **A "path leaves the skill" warning on plain `../` notation.** The guide mentions `../` to forbid it. It names no file.
  Source: [`plugins/typescript/skills/typescript-build-references/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-build-references/SKILL.md#L56)
- **"Description does not say when to use it".** "How to set up a new TypeScript project" already says exactly when to use it.
  Source: [`plugins/typescript/skills/typescript-project-setup/SKILL.md`](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-project-setup/SKILL.md#L3)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 9 to 7 (-2). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `install-unpinned` | -1 |
| `path-escapes-skill` | -1 |

## Proof

- [Proof folder](../proof/microsoft__typescript-skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/microsoft__typescript-skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/microsoft__typescript-skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/microsoft__typescript-skills/commands.json) with exit codes and timings.
