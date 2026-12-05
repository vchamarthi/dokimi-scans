# Stripe

Snapshot of [stripe/ai](https://github.com/stripe/ai/tree/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8) at `18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8` on the default branch, `main`.

Stripe publishes 11 distinct skill documents, with one source copy and six byte-identical provider copies per skill. The repository-level scan sees 77 files. Compare duplicates before interpreting portfolio totals. [Source](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/README.md#L12)

Stripe synchronizes the skills from its documentation and flags pull requests editing the copies. [Source](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/.github/workflows/guard-skills.yml#L5-L13)

See `source-inventory.json` for tracked skill paths, body hashes, and symlink targets.

## Independent source checks

The directory and projects skills instruct an agent to pipe the official CLI installer directly into a shell. Each instruction appears in seven tracked files representing the source and six provider packages. No command was executed and no compromise was observed. [Evidence 1](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-directory/SKILL.md#L49-L58) [Evidence 2](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-projects/SKILL.md#L59-L68)

## Baseline verdicts

Twenty-eight real occurrences come from four underlying instructions, each shipped in seven places. Two skills pipe a first-party installer straight into a shell. The dashboard skill installs @stripe/charts without a version, and the plan builder globally installs @stripe/cli without one. The ledger records eight false alarms and zero uncertain rows. No install or provider operation ran. [Verdicts](verdicts.json)

Two source documents exceed the recommended size, yielding 14 informational occurrences. The checker correctly identified 66 identical provider copies. Catalog evaluation rejected the aggregate tree for repeated skill names. Each of the six platforms receives a separate copy; the supplied whole-repository scope combines them. Every static evaluation result lacks a loadable task declaration. There were zero root guidance claims.

### Dokimi backlog

- The directory skill gives specific example requests (e.g., finding hosting and paying a vendor), yet every copy is flagged for lacking an activation condition. Recognize example prompts as selection evidence. [skills/stripe-directory/SKILL.md](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/skills/stripe-directory/SKILL.md#L3-L11)
- Inspect labels the test runner unknown. Each of six native Node test files imports node:test. The repository has no CI test command for the newly added workflow detector to inspect. Recognize explicit test-runner imports in source or report the scope of the detector. [tests/providers/claude/plugin/scripts/cli.test.mjs](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/tests/providers/claude/plugin/scripts/cli.test.mjs#L1-L17)
- An identity-keyed baseline evaluation summary has 11 entries for 77 paths. Use path-keyed records for the full inventory. The after-run at f2fe6c0e3 adds evaluation_rows alongside the legacy map; the baseline raw catalog already retains every path. Show per-distribution selection as a separate scope. [.github/workflows/guard-skills.yml](https://github.com/stripe/ai/blob/18b34650dd46dfe366d6c07e8f6eaad4f41ed8f8/.github/workflows/guard-skills.yml#L5-L13)

Only catalog eval returned 1. [Commands](commands.json)

## Fixes on the scan branch

Commit `35ddfc833` added runner detection from an explicit `node:test` import in a recognized test module. This source evidence identifies the runner without a CI execution claim. The per-path evaluation change landed in `426d67642`. See [the replay receipts](../effects.md) for measured changes.
