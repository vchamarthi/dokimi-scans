<!-- Built from proof/. Do not edit by hand. -->
# Hugging Face: `huggingface/skills`

**Real install hygiene issues, plus a few Dokimi misreadings.**

Scanned commit: [`b76dfd959d2b`](https://github.com/huggingface/skills/tree/b76dfd959d2b2efdd4ccd385df702a962b659cf2) on `main` · scanned 2 December 2026 · 19 skill files · 6 free commands in 8 seconds · 0 model calls

The repository has its skills plus a generated fallback guide that links to all of them. The marketplace installs the CLI skill first, as a bootstrap; other skills can be added on demand.

## Numbers

| Real | False alarm | Unclear | Information or repeat |
|---:|---:|---:|---:|
| 8 | 6 | 0 | 18 |

These are occurrences, not distinct problems. A problem that repeats in several copies counts once per copy. Terms are explained in the [study README](../README.md#terms-used).

Judged flags by rule:

| Rule | Real | False | Unclear |
|---|---:|---:|---:|
| `install-unpinned` | 6 | 2 | 0 |
| `path` | 0 | 2 | 0 |
| `pipe-to-shell` | 2 | 0 | 0 |
| `checks.test.runner-unknown` | 0 | 1 | 0 |
| `description-no-when` | 0 | 1 | 0 |

## What Dokimi found

- **The bootstrap CLI install pipes a download into bash.** The bootstrap skill runs a downloaded script in one step. The sentence-transformers jobs guide repeats it ([second place](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/train-sentence-transformers/references/hf_jobs_execution.md#L9)).
  *Why it matters:* The download source is legitimate. The issue is that it runs before anyone can read it.
  Source: [`skills/hf-cli/SKILL.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/hf-cli/SKILL.md#L6)
- **6 install commands without a fixed version.** For example, the Gradio skill installs `gradio[mcp]` with no version.
  *Why it matters:* Different install dates can give different releases.
  Source: [`skills/huggingface-gradio/SKILL.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/huggingface-gradio/SKILL.md#L126)
- **A tool fetched with `npx -y` and no version.** The datasets skill runs the hub tool through `npx -y`, which downloads whatever is newest.
  *Why it matters:* As above, and `-y` skips the prompt that would show what is being installed.
  Source: [`skills/huggingface-datasets/SKILL.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/huggingface-datasets/SKILL.md#L83)

## Where Dokimi was wrong

- **2 "missing file" warnings from a path example.** The guide uses `example.py` to explain how to write a relative path. Dokimi treated the example as a real file.
  Source: [`agentsmd/AGENTS.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/agentsmd/AGENTS.md#L51)
- **2 floating-install warnings that go against a stated policy.** One skill deliberately installs the latest versions unless the user asks for a fixed one. Another warning counted a local wheel file and a discouraged example as packages.
  Source: [`skills/hf-cloud-python-env-setup/SKILL.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/hf-cloud-python-env-setup/SKILL.md)
- **"Description does not say when to use it".** The description names the task, languages and runtime. It just does not say "when".
  Source: [`skills/transformers-js/SKILL.md`](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/transformers-js/SKILL.md)

## After the Dokimi fix

A fix is in progress in Dokimi. On this commit it takes the flags from 28 to 26 (-2). See [false-alarms.md](../false-alarms.md).

| Rule | Change |
|---|---:|
| `checks.test.runner-unknown` | -1 |
| `checks.typecheck.missing` | +1 |
| `repo scan fail` | -1 |
| `repo scan unresolved` | -1 |

## Proof

- [Proof folder](../proof/huggingface__skills/): command receipts, raw JSON output and every verdict.
- [Notes](../proof/huggingface__skills/notes.md) with source links for each verdict.
- [Every verdict](../proof/huggingface__skills/verdicts.json) (machine-readable).
- [Exact commands](../proof/huggingface__skills/commands.json) with exit codes and timings.
