# huggingface/skills

Public main was cloned shallowly and detached at [b76dfd959d2b2efdd4ccd385df702a962b659cf2](https://github.com/huggingface/skills/tree/b76dfd959d2b2efdd4ccd385df702a962b659cf2). The checkout was clean. Git ls-remote confirmed the same tip after checkout. Push is disabled locally.

## Package scope

There are 19 skills under skills/. The generated fallback at agentsmd/AGENTS.md links to all 19. README.md and .claude-plugin/marketplace.json describe hf-cli as the Claude marketplace bootstrap; additional skills can be installed on demand. The root Cursor manifest separately names the entire skills directory.

## What the checkout establishes

The recommended hf-cli bootstrap pipes a downloaded script directly into Bash. The same instruction occurs in the sentence-transformer Jobs guide. The API endpoint is legitimate; the actionable condition is that the downloaded bytes run immediately. Neither command was executed. [CLI skill, line 6](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/hf-cli/SKILL.md#L6) · [Jobs guide, line 9](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/train-sentence-transformers/references/hf_jobs_execution.md#L9)

Five bodies exceed the documented size guidance by line count or Dokimi's character-based token estimate. Several install examples let package versions float. These are reviewable properties; the scan did not observe a client load, fail, or select the wrong skill. [Agent Skills specification](https://agentskills.io/specification#progressive-disclosure)

## Dokimi backlog

- The generated guidance uses example.py to explain relative-path syntax. The scanner treats two pieces of the illustration as file claims. Use the text that introduces the illustration and its two paths as context. Preserve warnings in instructions that tell the reader to run or open a missing file named example.py. [Generated path example](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/agentsmd/AGENTS.md#L51)
- Repository inspection misses a runnable unittest entry point named in CI. Follow a workflow's explicit Python/uv invocation of a tracked test file and check for a standard test runner. [CI command](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/.github/workflows/generate-agents.yml#L58) · [unittest entry point](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/scripts/test_build_skill_distribution.py#L187)
- The Spaces install warning mingles an actual floating package with a versioned local wheel in a quoted Python command and “git+…” in a discouraged workaround. Parse the quoted command argument, distinguish local artifacts from package indexes, and reject abbreviated VCS examples as package names. [Wheel example](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/huggingface-spaces/references/3d-cuda-extensions.md#L39) · [VCS example](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/huggingface-spaces/references/requirements.md#L68)
- Mandatory pinning advice conflicts with the cloud environment skill's explicit latest-version policy. Report the reproducibility tradeoff and show the installation site. A narrow opt-out can preserve the signal for other skills. [Dependency policy](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/hf-cloud-python-env-setup/SKILL.md#L14)
- The transformers-js description names its task, target languages, runtime and backend. Detect imperative routing cues such as “Use [tool] to [task]” without requiring “when”. [Description](https://github.com/huggingface/skills/blob/b76dfd959d2b2efdd4ccd385df702a962b659cf2/skills/transformers-js/SKILL.md#L3)

## Reading the receipts

The per-skill findings in static catalog eval, its subject summaries and its inventory repeat the catalog-check findings in verdicts.json. That receipt labels 19 entries no_tasks because no Dokimi task manifests were supplied. The budget reports 13202 lazy characters from the fallback AGENTS.md and zero at startup for the default profile. Formats reports no package-format problems. CLI and registry behavior were not exercised.
