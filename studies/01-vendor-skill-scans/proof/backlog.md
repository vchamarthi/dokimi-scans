# Dokimi false positives and follow-up

Counts below refer to findings in the original scan. The per-repository ledgers identify every occurrence. A fix for one syntax does not resolve the entire category.

## Scanner changes on the fork

- Corrected Markdown block interpretation, recognised explicit output and absent-file references, matched parent-relative link labels to their destinations, and ignored bare parent-directory notation.
- Corrected command operands and prohibited-install handling, presentation selectors in emoji, JavaScript model-like identifiers and isolated Python data readers.
- Recognized additional explicit activation cues and TypeScript config and CI test runners. Preserved separate evaluation rows when two packages publish the same skill name.
- Recognized root skill governance cards and benchmark reports while retaining checks on instructional files.

## Baseline symptoms, causes and general remedies

### bundle-file-unreferenced · 512 occurrences

Governance records, benchmark results, files reached through siblings or globs, and tool-discovered content can be intentional. Distinguish distribution metadata from agent inputs and trace indirect references before recommending removal.

README.md:354–357 labels the root card and benchmark as publication artifacts. The skill sync requires the card, and .github/scripts/aggregate_benchmarks.py:484 reads the benchmark directly. [Review](NVIDIA__skills/notes.md)

### description-no-when · 253 occurrences

A phrase matcher misses explicit user tasks, slash commands, audience and trigger examples. Recognize unambiguous activation cues and report the limits of the matcher when the description needs human judgment.

The description says “Operate NVIDIA DOCA Management Service on a BlueField, Arm/x86 host, or Kubernetes pod: from DOCA 3.5 the local `dms-cli` (one command per…”. That task, input, or operating context gives the agent a selection condition despite the absence of the expected wording. [Review](NVIDIA__skills/notes.md)

### path-missing · 111 occurrences

A document can name an output, a file it explicitly excludes, another skill’s reference or the visible label of a valid Markdown link. Distinguish the role of the mention and validate the actual destination. Keep ordinary missing inputs visible.

The guide first identifies Kumo-TS as the source and clones it; the example runs in that checkout. The warning to add examples/quick_example.py to this skill uses the wrong scope. The external release was not tested. [Review](NVIDIA__skills/notes.md)

### install-unpinned · 19 occurrences

The parser can count quoted examples, warnings against an install, local build artifacts, VCS sources and interpreter arguments as packages. Parse the command operands and scope, keep actual floating package names, and show each source line behind aggregate findings.

Negative evaluation criterion for system-wide installation contains ordinary prose after the command. Unless, the and agent are words in that condition; there is no unversioned named package. [Review](NVIDIA__skills/notes.md)

### pipe-to-shell · 15 occurrences

A fixed inline program can consume downloaded bytes as data. Test inputs and saved scanner baselines can also quote a command without recommending it. Distinguish data readers, execution instructions and clearly identified negative test fixtures. Keep checks on executable fixture setup and install scripts.

evals/files/generate_csv.py:91 contains a test stimulus, stored scanner result, or detection rule. In this file the text is evidence of what the guard or agent is expected to reject. It is not an installation instruction. [Review](NVIDIA__skills/notes.md)

### link-missing · 9 occurrences

A Markdown-like sequence can occur inside a code example or name a file generated later. Respect Markdown block boundaries, the link base and explicit generation instructions.

[x: string]: any | TypeScript mapped/index signature, not a Markdown document reference. [Review](openai__plugins/notes.md)

### script-lint · 6 occurrences

A third-party lint rule can flag intentional subprocesses, fixed data queries or examples. Expose the source line, rule and evidence. Separate a construct requiring inspection from a confirmed defect.

All three F821 names are in evals/files/routing-dual/train_lightning.py:9 (two) and train_huggingface.py:8 (one). These are synthetic routing inputs with placeholder training objects, not packaged runnable applications. [Review](NVIDIA__skills/notes.md)

### checks.test.runner-unknown · 5 occurrences

Some projects declare their only test runner in a CI step. Recognize literal CI invocations and report how the runner was identified.

.github/workflows/generate-skill-metadata.yml:113 runs Python unittest discovery on .github/scripts/tests. The scanner missed a concrete CI runner. [Review](NVIDIA__skills/notes.md)

### hidden-unicode · 3 occurrences

A visible emoji may use a presentation selector. Honor valid emoji presentation sequences while keeping unrelated invisible characters visible.

- Format each severity label with a space between the emoji and the text, for example `❗ Critical`, `⚠️ Major`, and `ℹ️ Minor`. | A normal emoji presentation selector follows an emoji base. [Review](openai__plugins/notes.md)

### legacy-model-id · 2 occurrences

A model name can be an identifier in a program. Tokenize the source and distinguish executable identifiers from model strings.

references/preflight/scripts/preflight.py:655 uses o1 as a string prefix for provider detection; it does not invoke or recommend that model. [Review](NVIDIA__skills/notes.md)

### unresolved · 2 occurrences

A registry-domain placeholder can resemble a local filename. Use the enclosing example and retain unresolved status when the grammar is ambiguous.

Line 97 uses a registry-domain ellipsis as a container-image example. It names no repository file. [Review](NVIDIA__skills/notes.md)

### checks.lint.missing · 2 occurrences

The inspector does not recognize the content checks and validation steps used by Cloudflare and Vercel. Use scoped evidence from package scripts and explicit CI steps. Do not assume every command called validate is a lint check.

The repository runs a custom content lint in .github/workflows/references-check.yml:19–21 and semgrep scan in .github/workflows/semgrep.yml:30. The inspector does not recognize those surfaces. [Review](cloudflare__skills/notes.md)

### path · 2 occurrences

A path-shaped literal can be an example, package name, notation, or consumer-project path. Keep a distinct unresolved state and use the local sentence, source root and file role to identify checkout claims.

The sentence explicitly uses scripts/example.py as an example of how to rewrite a path; there is no claim that this file ships. [Review](huggingface__skills/notes.md)

### path-escapes-skill · 1 occurrences

A path can be example syntax or a reference within the supported installation unit. Require a named target and show which installation layout would actually lose it.

The guide explicitly prohibits including parent directories in the user’s project. The bare parent-directory notation names no bundled resource. [Review](microsoft__typescript-skills/notes.md)

### checks.typecheck.missing · 1 occurrences

The repository can declare the tool in a project config that the inventory does not discover. Recognize the config at its actual project root, preserve its directory, and describe discovery coverage.

packages/react-best-practices-build/tsconfig.json:2–15 enables strict checking of src/**/*; TypeScript is declared in that package’s package.json:29. [Review](vercel-labs__agent-skills/notes.md)

## Occurrence ledgers

- [NVIDIA/skills](NVIDIA__skills/verdicts.json) — bundle-file-unreferenced (482), description-no-when (128), path-missing (68), pipe-to-shell (14), install-unpinned (10), script-lint (4), unresolved (2), legacy-model-id (1), checks.test.runner-unknown (1)
- [amd/skills](amd__skills/verdicts.json) — bundle-file-unreferenced (25), checks.test.runner-unknown (1), script-lint (1), description-no-when (1), install-unpinned (1)
- [anthropics/skills](anthropics__skills/verdicts.json) — description-no-when (2), bundle-file-unreferenced (1)
- [cloudflare/skills](cloudflare__skills/verdicts.json) — description-no-when (11), install-unpinned (2), checks.lint.missing (1), checks.test.runner-unknown (1), path-missing (1), pipe-to-shell (1)
- [cursor/plugins](cursor__plugins/verdicts.json) — description-no-when (16)
- [github/lever](github__lever/verdicts.json) — path-missing (16), description-no-when (5), script-lint (1)
- [huggingface/skills](huggingface__skills/verdicts.json) — path (2), install-unpinned (2), checks.test.runner-unknown (1), description-no-when (1)
- [microsoft/typescript-skills](microsoft__typescript-skills/verdicts.json) — path-escapes-skill (1), description-no-when (1), install-unpinned (1)
- [openai/plugins](openai__plugins/verdicts.json) — description-no-when (78), path-missing (16), link-missing (9), install-unpinned (3), hidden-unicode (2), legacy-model-id (1)
- [openai/skills](openai__skills/verdicts.json) — path-missing (10), description-no-when (3), hidden-unicode (1)
- [stripe/ai](stripe__ai/verdicts.json) — description-no-when (7), checks.test.runner-unknown (1)
- [vercel-labs/agent-skills](vercel-labs__agent-skills/verdicts.json) — bundle-file-unreferenced (4), checks.lint.missing (1), checks.typecheck.missing (1)
