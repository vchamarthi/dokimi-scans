<!-- Built from proof/. Do not edit by hand. -->
# NVIDIA: `NVIDIA/skills`

**Many real problems, mostly broken links and copies that disagree, plus the largest share of Dokimi's false alarms.**

Scanned commit: [`04129ae32f6e`](https://github.com/NVIDIA/skills/tree/04129ae32f6e67b5ef60a03920cc9ce7745193ef) on `main` · scanned 2 December 2026 · 657 skill files · 6 free commands in 254 seconds · 0 model calls

NVIDIA publishes its skills as single folders, and some of them also inside plugin bundles. Where a skill exists in both places, a finding in one copy usually appears in the other. Plugin-bundle copies hold 22% of the confirmed occurrences on this page. The rest of the size comes from the catalog itself, the largest in this study. The repository's main branch has moved on since the scan (the scan used commit `04129ae3`; a later check found `b489b00d`).

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 636 | 710 | 30 | 3,329 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `bundle-file-unreferenced` | 88 | 482 | 12 |
| `link-escapes-skill` | 240 | 0 | 0 |
| `mirror-drift` | 154 | 0 | 0 |
| `description-no-when` | 0 | 128 | 3 |
| `install-unpinned` | 86 | 10 | 3 |
| `path-missing` | 0 | 68 | 4 |
| `name-mismatch` | 43 | 0 | 0 |
| `pipe-to-shell` | 5 | 14 | 0 |
| `allowed-tools-unknown` | 12 | 0 | 0 |
| `script-lint` | 0 | 4 | 8 |
| `legacy-model-id` | 8 | 1 | 0 |
| `checks.test.runner-unknown` | 0 | 1 | 0 |
| `unresolved` | 0 | 1 | 0 |
| `unresolved_identifier` | 0 | 1 | 0 |

## What Dokimi found

- **240 links point to files that do not exist.** These are relative links that leave the skill folder and land on nothing. For example, the BioIR benchmark guide links to `../../docs/ref/api.md`, which is not in the repository.
  *Why it matters:* A reader or an assistant that follows the link finds nothing. Some of the missing guides exist in NVIDIA's separate product repositories, which suggests the links were written for that layout.
  Source: [`skills/bioir-bench-perf-oss/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/skills/bioir-bench-perf-oss/SKILL.md#L98)
- **154 warnings about copies whose license fields differ.** The standalone Cosmos prediction skill declares one license. Its plugin copy declares that license plus a second one. Each pair of copies produces a warning on each side.
  *Why it matters:* Two copies of the same skill make different license claims. Only the maintainer can say which one is intended.
  Source: [`plugins/nvidia-tao-toolkit/skills/paidf-cosmos-predict/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-tao-toolkit/skills/paidf-cosmos-predict/SKILL.md) · [Standalone copy](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/skills/paidf-cosmos-predict/SKILL.md#L5) · [Plugin copy](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-tao-toolkit/skills/paidf-cosmos-predict/SKILL.md#L5)
- **43 skills whose declared name differs from their folder name.** The BioIR benchmark lives in the folder `bioir-bench-perf-oss`, but its frontmatter says its name is `bench-perf-oss`.
  *Why it matters:* The open Agent Skills format asks for the folder name and the declared name to match. Tools that follow the format strictly may reject or rename the skill.
  Source: [`skills/bioir-bench-perf-oss/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/skills/bioir-bench-perf-oss/SKILL.md#L16)
- **86 install commands without a fixed version.** For example, the Kumo anomaly fine-tuning guide says `pip install uv` with no version.
  *Why it matters:* Two people who follow the same guide on different days can get different software. A broken release upstream then breaks the skill with no change on NVIDIA's side.
  Source: [`plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md#L47)
- **8 examples that name retired AI models.** The TAO image-grounding configuration selects a Gemini preview model that Google has since shut down.
  *Why it matters:* A configuration copied from the guide can fail when it calls a model that no longer exists.
  Source: [`plugins/nvidia-tao-toolkit/skills/tao-generate-image-grounding/references/configuration.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-tao-toolkit/skills/tao-generate-image-grounding/references/configuration.md#L32)

## Where Dokimi was wrong

- **482 "unused file" warnings.** Dokimi advised removing skill cards and benchmark reports because no skill text names them. NVIDIA's README says these are publication files, and a release script reads the benchmark directly. Removing them would break publishing.
  Source: [`plugins/nvidia-doca/skills/doca-debug/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-doca/skills/doca-debug/SKILL.md) · [README](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/README.md#L354-L357) · [Release script](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/.github/scripts/aggregate_benchmarks.py#L484)
- **128 "description does not say when to use it" warnings.** The DOCA management skill says exactly what it is for and where it runs. It just does not use the word "when". Dokimi's phrase matcher missed it.
  Source: [`plugins/nvidia-doca/skills/doca-dms/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-doca/skills/doca-dms/SKILL.md#L4)
- **14 "download piped into a shell" warnings.** Most were test inputs. The quoted command is something the skill's own tests expect an assistant to refuse, not an instruction to run it.
  Source: [`plugins/nvidia-nvflare/skills/nvflare-fed-stats/evals/files/generate_csv.py`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-nvflare/skills/nvflare-fed-stats/evals/files/generate_csv.py#L91)
- **68 "missing file" warnings.** In this example the guide first clones another project and then runs a file from that project. The file was never meant to be inside the skill.
  Source: [`plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md`](https://github.com/NVIDIA/skills/blob/04129ae32f6e67b5ef60a03920cc9ce7745193ef/plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md#L254)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 2,671 to 2,224 (-447). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `bundle-file-unchecked` | -2 |
| `bundle-file-unreferenced` | -438 |
| `checks.test.runner-unknown` | -1 |
| `description-no-when` | -1 |
| `install-unpinned` | -1 |
| `path-escapes-skill` | -1 |
| `path-missing` | -3 |

## Proof

- [Proof folder](../proof/NVIDIA__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/NVIDIA__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/NVIDIA__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/NVIDIA__skills/commands.json) with exit codes and timings.
