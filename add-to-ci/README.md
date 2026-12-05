# Add Dokimi to your CI as a free scan

Every pull request gets checked for broken skills and wrong guidance before it merges. It takes 5 minutes to set up.

- **Free:** it calls no AI model and needs no account, key or secret.
- **Safe:** it only reads your repository and has read-only permission.
- **Quiet:** it fails only when a skill is broken: it can't load, its name differs from its folder name, or its description is over 1,024 characters. Everything else is a warning in the log.

## Steps

1. In your repository, create the file `.github/workflows/dokimi-free-scan.yml`.
2. Paste the template below into it. It is the same as [dokimi-free-scan.yml](dokimi-free-scan.yml) in this folder.
3. Commit it and open a pull request. The **Dokimi free scan** check appears on the pull request.
4. Click **Details** on the check to read the results.

That's all. There's nothing to configure.

## The template

```yaml
# Dokimi free scan: checks your AI skills and guidance files on every change.
# Free: no AI model is called, no account, no secret. Read-only.
# Copy this file to .github/workflows/dokimi-free-scan.yml in your repository.
name: Dokimi free scan

on:
  pull_request:
  push:
    branches: [main]
  workflow_dispatch:

permissions:
  contents: read

jobs:
  scan:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1  # v7.0.1
        with:
          persist-credentials: false

      # Installs Dokimi 0.2.0 at its exact commit, with locked dependencies.
      - uses: intel/dokimi/actions/setup@0883b7e92337c5e860a0c340fba8c1d76421851a  # v0.2.0
        with:
          dokimi-ref: 0883b7e92337c5e860a0c340fba8c1d76421851a

      # Fails the check if a skill cannot load or breaks the skill format.
      # Warnings (missing "use when", unpinned installs, missing links) are listed but do not fail.
      - name: Check skills
        run: dokimi catalog check --root . --kind skills --strict

      # Checks that files, commands and links named in AGENTS.md, CLAUDE.md and similar files exist.
      - name: Check guidance files
        run: dokimi repo scan .

      # Shows how much guidance text the assistant loads at the start, and what it skips. Never fails.
      - name: Show what the assistant loads
        if: always()
        run: dokimi repo budget . || true
```

If your default branch isn't `main`, change `branches: [main]` to its name.

## What you will see

We ran this exact template on a sample skill folder in this repository, so these are real outputs.

**A skill that can't load: the check fails (red).** The description had an unquoted colon:

```
# skills (2 declared under .; 1 ok, 0 warn, 1 error)
broken-skill   ERROR: ... has invalid YAML in its frontmatter
  error frontmatter-parse: frontmatter is not valid YAML: line 3: mapping values are not allowed here;
  quote a value that contains ": ", e.g. description: "Use when: ..."
release-notes  ok
```

**A skill with problems that still loads: the check passes (green), with warnings.**

```
# skills (2 declared under .; 1 ok, 1 warn, 0 error)
broken-skill   warn: link 'references/missing.md' names no file relative to the skill directory
  warn link-missing: link 'references/missing.md' names no file relative to the skill directory
  warn pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 8);
  save the file, read it, then run it
release-notes  ok
```

**Clean skills: the check passes (green).** It prints `1 ok, 0 warn, 0 error`.

## What each warning means

| The check says | What it means | What to do |
|---|---|---|
| `frontmatter-parse` (error) | The header at the top of the skill is broken, so the assistant can't load it | Put the description in quotes |
| Name or length error (error) | The skill's `name` differs from its folder name or isn't lowercase-with-dashes, or the description is over 1,024 characters | Rename the folder or the name so they match; shorten the description |
| `link-missing` | The skill links to a file that doesn't exist | Add the file or fix the link |
| `pipe-to-shell` | The skill downloads a script and runs it straight away | Download it, read it, then run it |
| `install-unpinned` | An install with no version, which breaks when a new release ships | Pin it, for example `pkg==1.2.3` |
| `description-no-when` | The description doesn't say when to use the skill, so the assistant may never pick it | Start the description with "Use when ..." |
| `description-near-duplicate` | Two skills say almost the same thing, so the assistant may pick the wrong one | Merge the two, or make them clearly different |

## Options

- **Silence a warning you disagree with.** Add `--ignore <code>` to the skills step, for example `--ignore description-no-when`. You can repeat it.
- **Fail when guidance names something that doesn't exist.** Add `--fail-on-fail` to the guidance step. Only do this if your repository has an `AGENTS.md`, `CLAUDE.md` or Copilot instructions file, because with none the step reports "incomplete" and fails.
- **Only run when skills change.** Under `pull_request:`, add `paths: ['**/SKILL.md', 'skills/**']`.
- **Try it on your laptop first:**

  ```bash
  pip install "dokimi==0.2.0"
  ```

  ```bash
  dokimi catalog check --root . --kind skills
  ```

## Known limits

- Some warnings are false alarms. In our [scan of 14 vendor catalogs](../studies/01-vendor-skill-scans/), two rules caused most of them:
  - the "unused file" rule, for files that are kept on purpose;
  - the "trigger wording" rule.

  Fixes are proposed in [a draft pull request](https://github.com/vchamarthi/dokimi/pull/106) and aren't in a Dokimi release yet. Warnings never fail the check, so these false alarms won't block a merge.
- The free scan checks the files themselves. It doesn't run an AI assistant. To measure whether an assistant actually loads or benefits from a skill, see the paid measurements in the [external repos study](../studies/02-external-repos/).
