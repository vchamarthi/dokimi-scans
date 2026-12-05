# Cloudflare

Snapshot of [cloudflare/skills](https://github.com/cloudflare/skills/tree/2487fd59c1c1dea517350e38d0a80ec13e03ee30) at `2487fd59c1c1dea517350e38d0a80ec13e03ee30` on the default branch, `main`.

The checkout contains 24 distinct skills. The vendor documents both plugin installation and standalone skill installation. Its Claude marketplace declares the repository root as the plugin source. [Source](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/README.md#L3-L7)

A vendor workflow checks code fences in the cloudflare skill’s references in advisory mode. [Source](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/.github/workflows/references-check.yml#L14-L22)

See `source-inventory.json` for tracked skill paths, body hashes, and symlink targets.

## Independent source checks

The Turnstile skill bundles a Python test module that imports unittest, subclasses TestCase and calls unittest.main(). It can identify its own runner without a pytest configuration. [Evidence 1](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/turnstile-spin/tests/test_persist_skill.py#L8-L14) [Evidence 2](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/turnstile-spin/tests/test_persist_skill.py#L80-L81)

## Baseline verdicts

Four confirmed findings are reproducibility conditions. The agents-sdk and cf-cli skills install packages with no fixed version. nextjs-on-cloudflare bootstraps upstream skills from a moving source. sandbox-migrate-to-next explicitly follows the moving preview tag. These are documented behaviors, and the last is intentional. We found 17 false alarms and nine uncertain occurrences. [Verdicts](verdicts.json)

Seven links between separately named skills resolve in the full plugin. They become unavailable when a user copies one folder. The path and installation qualification for each link are in the ledger. Three skills exceed the size recommendation. Six directional warnings and three merge hints concern stable, preview and migration variants; static comparison cannot settle selection accuracy. The three other uncertain rows involve npx in a consumer project with an unknown lockfile. Zero root guidance claims matched. The catalog nevertheless contained 24 skills.

### Dokimi backlog

- Eleven activation warnings miss descriptions that give concrete tasks without the expected trigger words. Recognize specific task-and-object descriptions or label the lexical test as a signal. [skills/agents-sdk/SKILL.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/agents-sdk/SKILL.md#L2-L5)
- The product chooser names another skill’s MCP reference. Resolving all references from the referring folder creates a nonexistent target. Resolve an explicitly named sibling skill, while preserving standalone-install caveats. [skills/cloudflare/SKILL.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/cloudflare/SKILL.md#L74-L78) · [skills/agents-sdk/references/mcp.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/agents-sdk/references/mcp.md)
- The Turnstile check mistakes JSON passed into a fixed Python interpreter expression for a downloaded program. Inspect the interpreter’s source argument and distinguish stdin data. [skills/turnstile-spin/SKILL.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/turnstile-spin/SKILL.md#L258-L262)
- Two npm warnings describe a local Wrangler invocation as an install. Both guides say they read an already installed version. Distinguish an explicit install from a possible npx fallback. [skills/artifacts/SKILL.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/artifacts/SKILL.md#L26-L29) · [skills/flagship/SKILL.md](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/flagship/SKILL.md#L24-L26)
- The runner inventory overlooks a standalone unittest program; its CI currently has no matching unittest run declaration. Detect explicit built-in runners in test source when reporting a missing runner. The lint inventory also overlooks the reference checker invoked by the vendor’s workflow. Tie workflow recognition to supported, literal commands and limit any absence claim to covered tooling. [skills/turnstile-spin/tests/test_persist_skill.py](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/skills/turnstile-spin/tests/test_persist_skill.py#L78-L81) · [.github/workflows/references-check.yml](https://github.com/cloudflare/skills/blob/2487fd59c1c1dea517350e38d0a80ec13e03ee30/.github/workflows/references-check.yml#L19-L21)

Exact commands, elapsed seconds and exit codes are in [commands.json](commands.json). The static evaluation repeated the catalog warnings; it executed no tasks.

## Fixes on the scan branch

Commits `35ddfc833` and `fd71b3509` added lookup for the explicitly named sibling skill and runner detection backed by the Python test module. Commit `2759be40e` added recognition of fixed Python expressions that consume downloaded data. The reference-lint workflow is a separate baseline false alarm. See [the replay receipts](../effects.md) for measured changes.
