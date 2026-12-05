<!-- Built from proof/. Do not edit by hand. -->
# AMD: `amd/skills`

**A few real problems, outnumbered by Dokimi false alarms about files AMD requires.**

Scanned commit: [`755d85d0b789`](https://github.com/amd/skills/tree/755d85d0b78906fbf741f6a0c29fa2ae752517e5) on `main` · scanned 2 December 2026 · 29 skill files · 6 free commands in 11 seconds · 0 model calls

AMD's catalog has its published skills plus helper skills inside an evaluation harness. AMD requires each skill to ship a human-facing skill card ([README](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/README.md#L128)).

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 11 | 29 | 2 | 49 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `bundle-file-unreferenced` | 1 | 25 | 0 |
| `install-unpinned` | 4 | 1 | 0 |
| `pipe-to-shell` | 3 | 0 | 0 |
| `script-lint` | 0 | 1 | 2 |
| `skill-load` | 3 | 0 | 0 |
| `checks.test.runner-unknown` | 0 | 1 | 0 |
| `description-no-when` | 0 | 1 | 0 |

## What Dokimi found

- **The ROCm doctor pipes a download into a shell.** A published skill runs a downloaded installer in one step. The other cases of this pattern (3 in all) are inside the evaluation harness.
  *Why it matters:* The script runs before anyone can read it.
  Source: [`skills/rocm-doctor/SKILL.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/rocm-doctor/SKILL.md#L93)
- **3 evaluation helpers that strict readers cannot load.** Each helper starts with a license comment, so its name and description come after the opening of the file instead of at the top.
  *Why it matters:* Tools that expect the frontmatter first cannot read these helpers. The published skills are not affected.
  Source: [`skills/tracelens-analysis-orchestrator/evals/skills/quality-llm-eval/SKILL.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/tracelens-analysis-orchestrator/evals/skills/quality-llm-eval/SKILL.md#L7)
- **4 install commands without a fixed version.** For example, the workload optimizer installs its package with `pip install` and no version.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/hyperloom-workload-optimizer/SKILL.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/hyperloom-workload-optimizer/SKILL.md#L67)
- **A worked example nobody links to.** The Quark quantization skill ships a worked example for a model it names, but never points to it.
  *Why it matters:* A useful file that the assistant is never told about is unlikely to be read.
  Source: [`skills/quark-torch-llm-ptq/references/example-fp8-qwen3-8b.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/quark-torch-llm-ptq/references/example-fp8-qwen3-8b.md)

## Where Dokimi was wrong

- **25 "unused file" warnings.** Almost all of them named AMD's required skill card. The rest named a script that another script runs, or guides the skill reaches through a wildcard.
  Source: [`skills/rocm-doctor/SKILL.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/rocm-doctor/SKILL.md) · [Script call](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/serving-llms-on-instinct/scripts/plan.py#L207)
- **Floating installs inside saved test replies.** The flagged commands are stored sample replies used by the skill's tests, not instructions.
  Source: [`skills/rocm-doctor/SKILL.md`](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/rocm-doctor/SKILL.md)
- **"Unknown test runner" warning.** CI runs Python's built-in unittest. Dokimi missed it.
  Source: [CI step](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/.github/workflows/validate.yml#L52)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 64 to 41 (-23). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `bundle-file-unreferenced` | -23 |
| `checks.test.runner-unknown` | -1 |
| `checks.typecheck.missing` | +1 |

## Proof

- [Proof folder](../proof/amd__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/amd__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/amd__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/amd__skills/commands.json) with exit codes and timings.
