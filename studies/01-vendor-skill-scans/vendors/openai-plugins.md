<!-- Built from proof/. Do not edit by hand. -->
# OpenAI (plugins): `openai/plugins`

**A large catalog with real but scattered problems. Most links that leave a skill folder still work inside the installed plugin.**

Scanned commit: [`981b02c0c440`](https://github.com/openai/plugins/tree/981b02c0c44058b595f3b4180002c3ae3c806d40) on `main` · scanned 2 December 2026 · 541 skill files · 6 free commands in 86 seconds · 0 model calls

This repository is OpenAI's catalog of separately installable plugins. Dokimi scans the whole repository at once, so it sees skills that no single installation would offer together. Of the links and paths that leave a skill folder, 602 resolve inside the same plugin and were recorded as information, not problems.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 191 | 109 | 55 | 2,113 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 102 | 3 | 25 |
| `description-no-when` | 0 | 78 | 10 |
| `name-mismatch` | 49 | 0 | 0 |
| `legacy-model-id` | 20 | 1 | 0 |
| `bundle-file-unreferenced` | 0 | 0 | 20 |
| `path-missing` | 3 | 16 | 0 |
| `link-missing` | 4 | 9 | 0 |
| `pipe-to-shell` | 9 | 0 | 0 |
| `hidden-unicode` | 0 | 2 | 0 |
| `link-escapes-skill` | 2 | 0 | 0 |
| `description-too-long` | 1 | 0 | 0 |
| `name-format` | 1 | 0 | 0 |

## What Dokimi found

- **2 links to Mixpanel guides that are not there.** The Mixpanel setup skill points readers to guides in a sibling skill. That sibling skill ships scripts but no references folder.
  *Why it matters:* Readers are sent to documentation that does not exist in the plugin.
  Source: [`plugins/mixpanel-headless/skills/setup/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/mixpanel-headless/skills/setup/SKILL.md#L175)
- **3 file paths that do not work from the skill folder.** The sequencing-analysis router says to read JSON reference files when choosing a pipeline. Neither is in the skill folder. Both exist one level up, at the plugin root.
  *Why it matters:* The instruction only works if the assistant guesses to look in the plugin root. If it reads the path as written, it finds nothing.
  Source: [`plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md#L20)
- **20 examples that use retired AI models.** For example, the Cloudflare agents reference uses `gpt-4` in its sample code.
  *Why it matters:* Code copied from the example calls a model that is retired, so it can fail.
  Source: [`plugins/cloudflare/skills/cloudflare/references/agents-sdk/README.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/cloudflare/skills/cloudflare/references/agents-sdk/README.md#L36)
- **9 instructions that pipe a download straight into a shell.** The Boltz CLI setup downloads an install script and runs it in one step. The plugin catalog also has 102 install commands without a fixed version.
  *Why it matters:* The script runs before anyone can read it. If the download changes, the instruction runs different code without warning.
  Source: [`plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md#L31)
- **49 skills whose declared name differs from their folder.** The folder `shadcn-best-practices` declares the name `shadcn`.
  *Why it matters:* The open Agent Skills format requires the two to match. Whether a given client rejects the skill was not tested.
  Source: [`plugins/build-web-apps/skills/shadcn-best-practices/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/build-web-apps/skills/shadcn-best-practices/SKILL.md#L2)

## Where Dokimi was wrong

- **78 "description does not say when to use it" warnings.** The descriptions name a clear task. They just do not use the trigger phrases Dokimi looks for.
  Source: [`plugins/cloudflare/skills/wrangler/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/cloudflare/skills/wrangler/SKILL.md)
- **16 "missing file" warnings.** Many of the paths name files that the guide tells the assistant to create, or files that belong to another component. They are not inputs that should already exist.
  Source: [`plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md#L24)
- **9 "broken link" warnings.** Dokimi read TypeScript type syntax such as `[x: string]` inside a code example as a Markdown link.
  Source: [`plugins/shopify/skills/shopify-hydrogen/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/shopify/skills/shopify-hydrogen/SKILL.md#L573)
- **2 "hidden character" warnings.** The flagged character is the normal marker that makes an emoji display in color. It hides nothing.
  Source: [`plugins/coderabbit/skills/coderabbit-review/SKILL.md`](https://github.com/openai/plugins/blob/981b02c0c44058b595f3b4180002c3ae3c806d40/plugins/coderabbit/skills/coderabbit-review/SKILL.md#L77)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 1,383 to 1,345 (-38). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `bundle-file-unchecked` | -1 |
| `bundle-file-unreferenced` | -7 |
| `description-no-when` | -4 |
| `hidden-unicode` | -2 |
| `install-unpinned` | -3 |
| `legacy-model-id` | -1 |
| `link-missing` | -9 |
| `path-escapes-skill` | -2 |
| `path-missing` | -9 |

## Proof

- [Proof folder](../proof/openai__plugins/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/openai__plugins/notes.md) with source links for each verdict.
- [Every verdict](../proof/openai__plugins/verdicts.json) (machine-readable).
- [Exact commands](../proof/openai__plugins/commands.json) with exit codes and timings.
