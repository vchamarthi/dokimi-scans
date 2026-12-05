"""Hand-written prose for the vendor pages.

Rules for this file:
- No counts and no GitHub URLs are typed here. Counts come from placeholders
  that build.py fills from the ledgers. Permalinks come from ledger rows or
  from {url:...} placeholders that build.py pins to the scanned commit.
- Every highlight and false alarm names a ledger row with a selector
  (verdict, code, location prefix). build.py stops if no row matches.

Placeholders (see build.py for the full list):
  {n:real:code}                 count in this vendor's ledger
  {n:real:code@path/prefix}     same, limited to locations under a prefix
  {n:info:a+info:b}             sum of several counts
  {url:path#L10|label}          permalink at this vendor's pinned commit
  {fact:name}                   a computed value from build.py
"""

# Date the six commands ran. It is not stored in the command receipts. It is
# the date on the original results page, and it matches the Dokimi baseline
# commit date and the NVIDIA snapshot date recorded in proof/.
SCAN_DATE = "2 December 2026"

# The draft pull request on a public fork that holds the scanner fixes.
FIX_PR_URL = "https://github.com/vchamarthi/dokimi/pull/106"

VENDORS = [
    {
        "slug": "nvidia",
        "key": "NVIDIA__skills",
        "name": "NVIDIA",
        "headline": "Links to files that are not in the catalog, and license fields that differ between copies of the same skill.",
        "verdict": "Many real problems, mostly broken links and copies that disagree, plus the largest share of Dokimi's false alarms.",
        "context": (
            "NVIDIA publishes its skills as single folders, and some of them also inside plugin bundles. "
            "Where a skill exists in both places, a finding in one copy usually appears in the other. "
            "Plugin-bundle copies hold {fact:nvidia_plugin_real} of the confirmed occurrences on this page. The rest of the size comes from the catalog itself, the largest in this study. "
            "The repository's main branch has moved on since the scan ({fact:head_moved})."
        ),
        "highlights": [
            {
                "sel": ("real", "link-escapes-skill", "skills/bioir-bench-perf-oss/SKILL.md:98"),
                "title": "{n:real:link-escapes-skill} links point to files that do not exist",
                "text": "These are relative links that leave the skill folder and land on nothing. For example, the BioIR benchmark guide links to `../../docs/ref/api.md`, which is not in the repository.",
                "why": "A reader or an assistant that follows the link finds nothing. Some of the missing guides exist in NVIDIA's separate product repositories, which suggests the links were written for that layout.",
            },
            {
                "sel": ("real", "mirror-drift", "plugins/nvidia-tao-toolkit/skills/paidf-cosmos-predict/SKILL.md"),
                "title": "{n:real:mirror-drift} warnings about copies whose license fields differ",
                "text": "The standalone Cosmos prediction skill declares one license. Its plugin copy declares that license plus a second one. Each pair of copies produces a warning on each side.",
                "why": "Two copies of the same skill make different license claims. Only the maintainer can say which one is intended.",
                "links": [("Standalone copy", "skills/paidf-cosmos-predict/SKILL.md#L5"), ("Plugin copy", "plugins/nvidia-tao-toolkit/skills/paidf-cosmos-predict/SKILL.md#L5")],
            },
            {
                "sel": ("real", "name-mismatch", "skills/bioir-bench-perf-oss/SKILL.md:16"),
                "title": "{n:real:name-mismatch} skills whose declared name differs from their folder name",
                "text": "The BioIR benchmark lives in the folder `bioir-bench-perf-oss`, but its frontmatter says its name is `bench-perf-oss`.",
                "why": "The open Agent Skills format asks for the folder name and the declared name to match. Tools that follow the format strictly may reject or rename the skill.",
            },
            {
                "sel": ("real", "install-unpinned", "plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md:47"),
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the Kumo anomaly fine-tuning guide says `pip install uv` with no version.",
                "why": "Two people who follow the same guide on different days can get different software. A broken release upstream then breaks the skill with no change on NVIDIA's side.",
            },
            {
                "sel": ("real", "legacy-model-id", "plugins/nvidia-tao-toolkit/skills/tao-generate-image-grounding/SKILL.md"),
                "at": "references/configuration.md#L32",
                "title": "{n:real:legacy-model-id} examples that name retired AI models",
                "text": "The TAO image-grounding configuration selects a Gemini preview model that Google has since shut down.",
                "why": "A configuration copied from the guide can fail when it calls a model that no longer exists.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "bundle-file-unreferenced", "plugins/nvidia-doca/skills/doca-debug/SKILL.md"),
                "title": "{n:false:bundle-file-unreferenced} \"unused file\" warnings",
                "text": "Dokimi advised removing skill cards and benchmark reports because no skill text names them. NVIDIA's README says these are publication files, and a release script reads the benchmark directly. Removing them would break publishing.",
                "links": [("README", "README.md#L354-L357"), ("Release script", ".github/scripts/aggregate_benchmarks.py#L484")],
            },
            {
                "sel": ("false", "description-no-when", "plugins/nvidia-doca/skills/doca-dms/SKILL.md:4"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The DOCA management skill says exactly what it is for and where it runs. It just does not use the word \"when\". Dokimi's phrase matcher missed it.",
            },
            {
                "sel": ("false", "pipe-to-shell", "plugins/nvidia-nvflare/skills/nvflare-fed-stats/SKILL.md"),
                "at": "evals/files/generate_csv.py#L91",
                "title": "{n:false:pipe-to-shell} \"download piped into a shell\" warnings",
                "text": "Most were test inputs. The quoted command is something the skill's own tests expect an assistant to refuse, not an instruction to run it.",
            },
            {
                "sel": ("false", "path-missing", "plugins/nvidia-tao-toolkit/skills/tao-finetune-kumo-anomaly/SKILL.md:254"),
                "title": "{n:false:path-missing} \"missing file\" warnings",
                "text": "In this example the guide first clones another project and then runs a file from that project. The file was never meant to be inside the skill.",
            },
        ],
    },
    {
        "slug": "openai-plugins",
        "key": "openai__plugins",
        "name": "OpenAI (plugins)",
        "headline": "{n:real:link-escapes-skill} missing Mixpanel guides, floating installs and retired model names; most cross-folder links were fine.",
        "verdict": "A large catalog with real but scattered problems. Most links that leave a skill folder still work inside the installed plugin.",
        "context": (
            "This repository is OpenAI's catalog of separately installable plugins. "
            "Dokimi scans the whole repository at once, so it sees skills that no single installation would offer together. "
            "Of the links and paths that leave a skill folder, {n:info:link-escapes-skill+info:path-escapes-skill} resolve inside the same plugin and were recorded as information, not problems."
        ),
        "highlights": [
            {
                "sel": ("real", "link-escapes-skill", "plugins/mixpanel-headless/skills/setup/SKILL.md:175"),
                "title": "{n:real:link-escapes-skill} links to Mixpanel guides that are not there",
                "text": "The Mixpanel setup skill points readers to guides in a sibling skill. That sibling skill ships scripts but no references folder.",
                "why": "Readers are sent to documentation that does not exist in the plugin.",
            },
            {
                "sel": ("real", "path-missing", "plugins/ngs-analysis/skills/ngs-analysis-router/SKILL.md:20"),
                "title": "{n:real:path-missing} file paths that do not work from the skill folder",
                "text": "The sequencing-analysis router says to read JSON reference files when choosing a pipeline. Neither is in the skill folder. Both exist one level up, at the plugin root.",
                "why": "The instruction only works if the assistant guesses to look in the plugin root. If it reads the path as written, it finds nothing.",
            },
            {
                "sel": ("real", "legacy-model-id", "plugins/cloudflare/skills/cloudflare/references/agents-sdk/README.md:36"),
                "title": "{n:real:legacy-model-id} examples that use retired AI models",
                "text": "For example, the Cloudflare agents reference uses `gpt-4` in its sample code.",
                "why": "Code copied from the example calls a model that is retired, so it can fail.",
            },
            {
                "sel": ("real", "pipe-to-shell", "plugins/boltz-api-cli/skills/boltz-cli-setup/SKILL.md:31"),
                "title": "{n:real:pipe-to-shell} instructions that pipe a download straight into a shell",
                "text": "The Boltz CLI setup downloads an install script and runs it in one step. The plugin catalog also has {n:real:install-unpinned} install commands without a fixed version.",
                "why": "The script runs before anyone can read it. If the download changes, the instruction runs different code without warning.",
            },
            {
                "sel": ("real", "name-mismatch", "plugins/build-web-apps/skills/shadcn-best-practices/SKILL.md:2"),
                "title": "{n:real:name-mismatch} skills whose declared name differs from their folder",
                "text": "The folder `shadcn-best-practices` declares the name `shadcn`.",
                "why": "The open Agent Skills format requires the two to match. Whether a given client rejects the skill was not tested.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "description-no-when", "plugins/cloudflare/skills/wrangler/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The descriptions name a clear task. They just do not use the trigger phrases Dokimi looks for.",
            },
            {
                "sel": ("false", "path-missing", "plugins/build-macos-apps/skills/swiftui-patterns/SKILL.md:24"),
                "title": "{n:false:path-missing} \"missing file\" warnings",
                "text": "Many of the paths name files that the guide tells the assistant to create, or files that belong to another component. They are not inputs that should already exist.",
            },
            {
                "sel": ("false", "link-missing", "plugins/shopify/skills/shopify-hydrogen/SKILL.md:573"),
                "title": "{n:false:link-missing} \"broken link\" warnings",
                "text": "Dokimi read TypeScript type syntax such as `[x: string]` inside a code example as a Markdown link.",
            },
            {
                "sel": ("false", "hidden-unicode", "plugins/coderabbit/skills/coderabbit-review/SKILL.md:77"),
                "title": "{n:false:hidden-unicode} \"hidden character\" warnings",
                "text": "The flagged character is the normal marker that makes an emoji display in color. It hides nothing.",
            },
        ],
    },
    {
        "slug": "openai-skills",
        "key": "openai__skills",
        "name": "OpenAI (skills, deprecated)",
        "headline": "Both copies of the model guide still recommend retired models; the catalog itself is marked deprecated.",
        "verdict": "A deprecated catalog that still ships out-of-date model advice.",
        "context": (
            "The README marks this catalog as deprecated and points to the plugins catalog ({url:README.md#L1|README}). "
            "Treat the findings as a snapshot of what older installs still contain."
        ),
        "highlights": [
            {
                "sel": ("real", "legacy-model-id", "skills/.curated/openai-docs/references/latest-model.md:16"),
                "title": "{n:real:legacy-model-id} mentions of retired models as current advice",
                "text": "The model guide lists retired models under its current recommendations. The same guide also ships in a second folder, so the problem appears in both ({url:skills/.system/openai-docs/references/latest-model.md#L16|other copy}).",
                "why": "An assistant that reads this guide can suggest models that no longer work.",
            },
            {
                "sel": ("real", "pipe-to-shell", "skills/.curated/sentry/SKILL.md:18"),
                "title": "{n:real:pipe-to-shell} instructions that pipe a download straight into a shell",
                "text": "The Sentry skill installs its CLI by piping a downloaded script into bash.",
                "why": "The script runs before anyone can read it.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/.curated/pdf/SKILL.md:32"),
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the PDF skill installs its Python packages with no versions.",
                "why": "Different install dates can give different releases.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "path-missing", "skills/.system/skill-creator/SKILL.md:100"),
                "title": "{n:false:path-missing} \"missing file\" warnings",
                "text": "The skill-creator guide lists made-up example file names to show authors how to lay out their own skill. Another warning named an image that the skill tells the assistant to generate.",
            },
            {
                "sel": ("false", "hidden-unicode", "skills/.curated/figma-generate-library/references/naming-conventions.md:216"),
                "title": "{n:false:hidden-unicode} \"hidden character\" warning",
                "text": "A normal emoji display marker, not hidden text.",
            },
            {
                "sel": ("false", "description-no-when", "skills/.curated/gh-address-comments/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The descriptions state a specific task without the trigger phrases Dokimi expects.",
            },
        ],
    },
    {
        "slug": "anthropic",
        "key": "anthropics__skills",
        "name": "Anthropic",
        "headline": "An evaluation helper defaults to a retired Claude model; a description is over the length limit.",
        "verdict": "Few problems. The most useful one is a retired model set as a program default.",
        "context": (
            "The README describes the skills as examples plus one starter template ({url:README.md|README}). "
            "Most retired-model mentions Dokimi flagged ({n:info:legacy-model-id}) were in history notes, migration guides or example metadata, where naming an old model is expected. "
            "Those were recorded as information, not problems."
        ),
        "highlights": [
            {
                "sel": ("real", "legacy-model-id", "skills/mcp-builder/scripts/evaluation.py:223"),
                "title": "The MCP evaluation helper defaults to a retired model",
                "text": "The evaluation script uses a retired Claude 3.7 Sonnet model when no model is given. Its documented command line also passes a retired model ({url:skills/mcp-builder/scripts/evaluation.py#L318|example}).",
                "why": "A default is what runs when nobody thinks about it. Anyone who runs the helper as documented can get a failed call.",
            },
            {
                "sel": ("real", "description-too-long", "skills/claude-api/SKILL.md:3"),
                "title": "A description is longer than the format allows",
                "text": "The Claude API skill's description is longer than the open Agent Skills format's character limit.",
                "why": "Tools that enforce the limit may cut the description or reject the skill.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/mcp-builder/SKILL.md:64"),
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the MCP builder runs a migration tool tagged `@latest`.",
                "why": "The command can behave differently from one week to the next.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "bundle-file-unreferenced", "skills/canvas-design/SKILL.md:108"),
                "title": "Font license files called \"unused\"",
                "text": "The skill points to its font folder, and the license notices travel with the fonts. Removing them would drop the licenses.",
            },
            {
                "sel": ("false", "description-no-when", "skills/theme-factory/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The descriptions use clear cues such as \"ideal for\" that Dokimi's phrase list did not include.",
            },
        ],
    },
    {
        "slug": "cursor",
        "key": "cursor__plugins",
        "name": "Cursor",
        "headline": "A marketplace skill cannot load because its description breaks YAML.",
        "verdict": "A small number of precise, fixable packaging errors.",
        "context": (
            "The marketplace mixes first-party and third-party plugins. One plugin family generates adapted copies of its skills for other assistants, "
            "so differences between those copies are expected ({url:pstack/README.md#L30|generation notes})."
        ),
        "highlights": [
            {
                "sel": ("real", "frontmatter-parse", "agent-compatibility/skills/check-agent-compatibility/SKILL.md:3"),
                "title": "A skill that cannot be read",
                "text": "The description contains a colon followed by a space and is not in quotes. That makes the frontmatter invalid YAML.",
                "why": "A tool that reads the frontmatter strictly will fail to load the skill at all. The fix is one pair of quotes.",
            },
            {
                "sel": ("real", "name-mismatch", "third_party/x/skills/x-api-mcp-guide/SKILL.md:2"),
                "title": "{n:real:name-mismatch} third-party skills with names that break the format",
                "text": "The X plugin's skills use names like `X MCP guide`, with spaces and capitals, which also differ from their folder names.",
                "why": "The open Agent Skills format requires lowercase names with hyphens that match the folder.",
            },
            {
                "sel": ("real", "description-too-long", "cursor-sdk/skills/cursor-sdk/SKILL.md:3"),
                "title": "A description is longer than the format allows",
                "text": "The Cursor SDK skill's description is over the character limit.",
                "why": "Tools that enforce the limit may cut or reject it.",
            },
            {
                "sel": ("real", "pipe-to-shell", "pstack/skills/make-bot-ui/SKILL.md:89"),
                "title": "{n:real:pipe-to-shell} instructions that pipe a download into a root shell",
                "text": "The bot UI skill installs Tailscale by piping a download into `sudo sh`. The same line appears in a generated copy.",
                "why": "Downloaded code runs with administrator rights before anyone reads it.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "description-no-when", "cursor-team-kit/skills/check-compiler-errors/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "Every false alarm in this repository came from this one rule. The descriptions name a specific task.",
            },
        ],
    },
    {
        "slug": "vercel",
        "key": "vercel-labs__agent-skills",
        "name": "Vercel",
        "headline": "Compiled guides contain {n:real:link} broken links; every intended file exists elsewhere in the skill.",
        "verdict": "Broken links in compiled guides, each with an obvious fix.",
        "context": (
            "Vercel builds a single compiled guide (`AGENTS.md`) for some skills from many small rule files. "
            "The links in the compiled guide kept the paths that only work from the original rule files."
        ),
        "highlights": [
            {
                "sel": ("real", "link", "skills/react-best-practices/AGENTS.md:116"),
                "title": "{n:real:link@skills/react-best-practices/} broken links in the React best-practices guide",
                "text": "The guide links to `./async-defer-await.md`, but the file is in the `rules/` folder ({url:skills/react-best-practices/rules/async-defer-await.md|actual file}).",
                "why": "The guide's cross-references do not work, even though the content exists one folder down.",
            },
            {
                "sel": ("real", "link", "skills/react-view-transitions/AGENTS.md:366"),
                "title": "{n:real:link@skills/react-view-transitions/} broken links in the React View Transitions guide",
                "text": "The guide links to `css-recipes.md`, but the file is under `references/` ({url:skills/react-view-transitions/references/css-recipes.md|actual file}).",
                "why": "Same cause: the build step copied links without adjusting the folder.",
            },
            {
                "sel": ("real", "name-mismatch", "skills/react-best-practices/SKILL.md:2"),
                "title": "{n:real:name-mismatch} skills whose declared name differs from their folder",
                "text": "The folder `react-best-practices` declares the name `vercel-react-best-practices`.",
                "why": "The open Agent Skills format requires the two to match.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/deploy-to-vercel/SKILL.md"),
                "at": "SKILL.md#L141",
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the deploy skill installs the Vercel CLI globally with no version.",
                "why": "Different install dates can give different releases.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "bundle-file-unreferenced", "skills/vercel-optimize/SKILL.md"),
                "title": "{n:false:bundle-file-unreferenced} \"unused file\" warnings",
                "text": "Dokimi suggested removing helper modules that other shipped scripts import, and rule files that the skill lists by name without the `.md` ending.",
                "links": [("Import", "skills/vercel-optimize/scripts/gate-investigations.mjs#L7-L10")],
            },
            {
                "sel": ("false", "checks.typecheck.missing", "repository"),
                "title": "\"No type checking\" warning",
                "text": "The repository has a strict TypeScript configuration in a sub-package. Dokimi did not look there.",
                "links": [("tsconfig.json", "packages/react-best-practices-build/tsconfig.json#L2-L15")],
            },
            {
                "sel": ("false", "checks.lint.missing", "repository"),
                "title": "\"No lint check\" warning",
                "text": "A custom validator checks the rule documents in CI. Dokimi does not recognize custom validators.",
                "links": [("Validator", "packages/react-best-practices-build/src/validate.ts#L21-L36")],
            },
        ],
    },
    {
        "slug": "stripe",
        "key": "stripe__ai",
        "name": "Stripe",
        "headline": "{fact:source_conditions} install instructions, each repeated in all {fact:copies_each} packaged copies.",
        "verdict": "{n:real:*} confirmed occurrences that come from just {fact:source_conditions} instructions, each shipped {fact:copies_each} times.",
        "context": (
            "Stripe keeps one source copy of each skill and publishes identical copies for several assistant platforms ({url:skills/README.md#L12|README}). "
            "Dokimi scans all copies, so one instruction becomes one finding per copy. Count the source instructions before planning repair work."
        ),
        "highlights": [
            {
                "sel": ("real", "pipe-to-shell", "skills/stripe-directory/SKILL.md"),
                "at": "SKILL.md#L55",
                "title": "The directory skill pipes the CLI installer into a shell",
                "text": "It downloads Stripe's own installer and runs it in one step.",
                "why": "The installer is first-party, but it runs before anyone can read it, and the instruction does not check what was downloaded.",
            },
            {
                "sel": ("real", "pipe-to-shell", "skills/stripe-projects/SKILL.md"),
                "at": "SKILL.md#L65",
                "title": "The projects skill does the same",
                "text": "Same pattern, same installer.",
                "why": "As above.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/stripe-bfcm-dashboard/SKILL.md"),
                "at": "SKILL.md#L28",
                "title": "The dashboard skill installs a charts package with no version",
                "text": "It says `npm install @stripe/charts` without a version.",
                "why": "Different install dates can give different releases.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/stripe-implementation-planner/SKILL.md"),
                "at": "SKILL.md#L64",
                "title": "The planner installs the Stripe CLI globally with no version",
                "text": "When the CLI is missing, the skill installs it globally without a version.",
                "why": "As above, and a global install also changes the user's machine for other projects.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "description-no-when", "skills/stripe-directory/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The description lists concrete example requests. That is a clear signal of when to use it, but not one Dokimi recognized.",
            },
            {
                "sel": ("false", "checks.test.runner-unknown", "repository"),
                "title": "\"Unknown test runner\" warning",
                "text": "The test files import Node's built-in test runner. Dokimi did not look inside them.",
                "links": [("Test file", "tests/providers/claude/plugin/scripts/cli.test.mjs#L1-L17")],
            },
        ],
    },
    {
        "slug": "amd",
        "key": "amd__skills",
        "name": "AMD",
        "headline": "{n:real:skill-load} evaluation helpers fail strict loading; Dokimi also wrongly suggested removing files AMD requires.",
        "verdict": "A few real problems, outnumbered by Dokimi false alarms about files AMD requires.",
        "context": (
            "AMD's catalog has its published skills plus helper skills inside an evaluation harness. "
            "AMD requires each skill to ship a human-facing skill card ({url:README.md#L128|README})."
        ),
        "highlights": [
            {
                "sel": ("real", "pipe-to-shell", "skills/rocm-doctor/SKILL.md"),
                "at": "SKILL.md#L93",
                "title": "The ROCm doctor pipes a download into a shell",
                "text": "A published skill runs a downloaded installer in one step. The other cases of this pattern ({n:real:pipe-to-shell} in all) are inside the evaluation harness.",
                "why": "The script runs before anyone can read it.",
            },
            {
                "sel": ("real", "skill-load", "skills/tracelens-analysis-orchestrator/evals/skills/quality-llm-eval/SKILL.md"),
                "at": "SKILL.md#L7",
                "title": "{n:real:skill-load} evaluation helpers that strict readers cannot load",
                "text": "Each helper starts with a license comment, so its name and description come after the opening of the file instead of at the top.",
                "why": "Tools that expect the frontmatter first cannot read these helpers. The published skills are not affected.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/hyperloom-workload-optimizer/SKILL.md"),
                "at": "SKILL.md#L67",
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the workload optimizer installs its package with `pip install` and no version.",
                "why": "Different install dates can give different releases.",
            },
            {
                "sel": ("real", "bundle-file-unreferenced", "skills/quark-torch-llm-ptq/SKILL.md"),
                "at": "references/example-fp8-qwen3-8b.md",
                "title": "A worked example nobody links to",
                "text": "The Quark quantization skill ships a worked example for a model it names, but never points to it.",
                "why": "A useful file that the assistant is never told about is unlikely to be read.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "bundle-file-unreferenced", "skills/rocm-doctor/SKILL.md"),
                "title": "{n:false:bundle-file-unreferenced} \"unused file\" warnings",
                "text": "Almost all of them named AMD's required skill card. The rest named a script that another script runs, or guides the skill reaches through a wildcard.",
                "links": [("Script call", "skills/serving-llms-on-instinct/scripts/plan.py#L207")],
            },
            {
                "sel": ("false", "install-unpinned", "skills/rocm-doctor/SKILL.md"),
                "title": "Floating installs inside saved test replies",
                "text": "The flagged commands are stored sample replies used by the skill's tests, not instructions.",
            },
            {
                "sel": ("false", "checks.test.runner-unknown", "."),
                "title": "\"Unknown test runner\" warning",
                "text": "CI runs Python's built-in unittest. Dokimi missed it.",
                "links": [("CI step", ".github/workflows/validate.yml#L52")],
            },
        ],
    },
    {
        "slug": "huggingface",
        "key": "huggingface__skills",
        "name": "Hugging Face",
        "headline": "{n:real:pipe-to-shell} guides pipe a downloaded installer into a shell; a path example was misread as missing files.",
        "verdict": "Real install hygiene issues, plus a few Dokimi misreadings.",
        "context": (
            "The repository has its skills plus a generated fallback guide that links to all of them. "
            "The marketplace installs the CLI skill first, as a bootstrap; other skills can be added on demand."
        ),
        "highlights": [
            {
                "sel": ("real", "pipe-to-shell", "skills/hf-cli/SKILL.md"),
                "at": "SKILL.md#L6",
                "title": "The bootstrap CLI install pipes a download into bash",
                "text": "The bootstrap skill runs a downloaded script in one step. The sentence-transformers jobs guide repeats it ({url:skills/train-sentence-transformers/references/hf_jobs_execution.md#L9|second place}).",
                "why": "The download source is legitimate. The issue is that it runs before anyone can read it.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/huggingface-gradio/SKILL.md"),
                "at": "SKILL.md#L126",
                "title": "{n:real:install-unpinned} install commands without a fixed version",
                "text": "For example, the Gradio skill installs `gradio[mcp]` with no version.",
                "why": "Different install dates can give different releases.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/huggingface-datasets/SKILL.md"),
                "at": "SKILL.md#L83",
                "title": "A tool fetched with `npx -y` and no version",
                "text": "The datasets skill runs the hub tool through `npx -y`, which downloads whatever is newest.",
                "why": "As above, and `-y` skips the prompt that would show what is being installed.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "path", "agentsmd/AGENTS.md:51"),
                "title": "{n:false:path} \"missing file\" warnings from a path example",
                "text": "The guide uses `example.py` to explain how to write a relative path. Dokimi treated the example as a real file.",
            },
            {
                "sel": ("false", "install-unpinned", "skills/hf-cloud-python-env-setup/SKILL.md"),
                "title": "{n:false:install-unpinned} floating-install warnings that go against a stated policy",
                "text": "One skill deliberately installs the latest versions unless the user asks for a fixed one. Another warning counted a local wheel file and a discouraged example as packages.",
            },
            {
                "sel": ("false", "description-no-when", "skills/transformers-js/SKILL.md"),
                "title": "\"Description does not say when to use it\"",
                "text": "The description names the task, languages and runtime. It just does not say \"when\".",
            },
        ],
    },
    {
        "slug": "google-gemini",
        "key": "google-gemini__gemini-skills",
        "name": "Google Gemini",
        "headline": "The CLI guide runs an installer from a changing branch; retired model names were correctly treated as migration notes.",
        "verdict": "A small catalog with {n:real:*} real findings and no false alarms.",
        "context": (
            "Google labels this repository as not an officially supported product ({url:README.md|README}). "
            "Dokimi flagged {n:info:legacy-model-id} retired model names. All were in history notes, migration tables or legacy comparisons, so they were recorded as information, not problems."
        ),
        "highlights": [
            {
                "sel": ("real", "pipe-to-shell", "skills/gemini-api-cli/SKILL.md:16"),
                "title": "The CLI skill pipes an installer from the main branch into bash",
                "text": "The script comes from the moving `main` branch and runs in one step.",
                "why": "The installed code can change at any time, and it runs before anyone reads it.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/gemini-api-dev/SKILL.md:46"),
                "title": "{n:real:install-unpinned} upgrade commands without a fixed version",
                "text": "Several skills tell users to upgrade the Python SDK with `pip install -U` and no version.",
                "why": "Different install dates can give different releases.",
            },
        ],
        "false_alarms": [],
    },
    {
        "slug": "microsoft",
        "key": "microsoft__typescript-skills",
        "name": "Microsoft",
        "headline": "{n:real:install-unpinned} guides fetch tools without fixed versions; a warning contradicted a guide that forbids the download.",
        "verdict": "A small catalog. All real findings are floating tool downloads.",
        "context": "The plugin ships a handful of TypeScript skills. Its AGENTS.md separates the implemented skills from a stub.",
        "highlights": [
            {
                "sel": ("real", "install-unpinned", "plugins/typescript/skills/typescript-build-references/SKILL.md:22"),
                "title": "A checker fetched with `npx --yes` and no version",
                "text": "The build-references guide runs a workspace checker through `npx --yes` with no version.",
                "why": "`--yes` skips the prompt, and with no version the newest release runs.",
            },
            {
                "sel": ("real", "install-unpinned", "plugins/typescript/skills/typescript-project-setup/SKILL.md:10"),
                "title": "New projects get whatever TypeScript is newest",
                "text": "The setup guide asks for the latest TypeScript and installs Node types with no version.",
                "why": "Two new projects set up a week apart can differ.",
            },
            {
                "sel": ("real", "install-unpinned", "plugins/typescript/skills/typescript-publish-types/SKILL.md:264"),
                "title": "Publication checkers fetched with no version",
                "text": "Both checkers run through `npx --yes` with no version.",
                "why": "As above.",
            },
            {
                "sel": ("real", "install-unpinned", "plugins/typescript/skills/typescript-update/SKILL.md:36"),
                "title": "A patch tool fetched with no version",
                "text": "The update guide runs `patch-package` through `npx -y` with no version.",
                "why": "As above.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "install-unpinned", "plugins/typescript/skills/typescript-strict/SKILL.md:13"),
                "title": "A warning that reversed the guide's own advice",
                "text": "The guide tells the reader not to download the compiler and to use the local one. Dokimi flagged the forbidden command as if it were recommended.",
            },
            {
                "sel": ("false", "path-escapes-skill", "plugins/typescript/skills/typescript-build-references/SKILL.md:56"),
                "title": "A \"path leaves the skill\" warning on plain `../` notation",
                "text": "The guide mentions `../` to forbid it. It names no file.",
            },
            {
                "sel": ("false", "description-no-when", "plugins/typescript/skills/typescript-project-setup/SKILL.md:3"),
                "title": "\"Description does not say when to use it\"",
                "text": "\"How to set up a new TypeScript project\" already says exactly when to use it.",
            },
        ],
    },
    {
        "slug": "cloudflare",
        "key": "cloudflare__skills",
        "name": "Cloudflare",
        "headline": "{n:real:install-unpinned} guides use floating install commands; a JSON reply piped into a fixed script was mistaken for downloaded code.",
        "verdict": "Few real problems. Dokimi's false alarms outnumbered them.",
        "context": (
            "Cloudflare documents both whole-plugin and single-skill installs ({url:README.md#L3-L7|README}). "
            "Some links between skills work in the full plugin but break if one folder is copied alone. Those were recorded as information, with that caveat noted in the ledger."
        ),
        "highlights": [
            {
                "sel": ("real", "install-unpinned", "skills/agents-sdk/SKILL.md"),
                "at": "SKILL.md#L81-L86",
                "title": "The Agents SDK skill installs packages without versions",
                "text": "The install block names the packages but no versions.",
                "why": "Different install dates can give different releases.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/cf-cli/SKILL.md"),
                "at": "SKILL.md#L34",
                "title": "The CLI skill installs the CLI globally without a version",
                "text": "A global install with no version.",
                "why": "As above, and a global install affects other projects on the machine.",
            },
            {
                "sel": ("real", "install-unpinned", "skills/nextjs-on-cloudflare/SKILL.md"),
                "at": "SKILL.md#L24",
                "title": "The Next.js skill pulls other skills from a moving source",
                "text": "It bootstraps upstream skills with neither the installer version nor the source revision fixed.",
                "why": "What gets installed can change without any change here.",
            },
        ],
        "false_alarms": [
            {
                "sel": ("false", "description-no-when", "skills/agents-sdk/SKILL.md"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "Descriptions such as \"Build, debug, or review Cloudflare Agents SDK applications\" name a clear task.",
            },
            {
                "sel": ("false", "pipe-to-shell", "skills/turnstile-spin/SKILL.md"),
                "at": "SKILL.md#L258-L262",
                "title": "A JSON reply mistaken for downloaded code",
                "text": "The skill pipes an API reply into a fixed Python one-liner that only parses it. The download is data, not a program.",
            },
            {
                "sel": ("false", "path-missing", "skills/cloudflare/SKILL.md:77"),
                "title": "A reference to another skill's file",
                "text": "The guide says the file belongs to the Agents SDK skill, and it is there ({url:skills/agents-sdk/references/mcp.md|file}). Dokimi looked in the wrong folder.",
            },
            {
                "sel": ("false", "checks.lint.missing", "repository"),
                "title": "\"No lint check\" warning",
                "text": "CI runs a custom reference checker and a Semgrep scan. Dokimi did not recognize them.",
                "links": [("Workflow", ".github/workflows/references-check.yml#L19-L21")],
            },
        ],
    },
    {
        "slug": "supabase",
        "key": "supabase__agent-skills",
        "name": "Supabase",
        "headline": "A published instruction links to a file on a contributor's own computer.",
        "verdict": "{n:real:*} real finding and no false alarms.",
        "context": "The repository has {fact:skill_files} skills. Its root CLAUDE.md is a link to AGENTS.md, so assistants that read either file get the same guide.",
        "highlights": [
            {
                "sel": ("real", "link", "AGENTS.md:10"),
                "title": "A link to a contributor's own computer",
                "text": "The prerequisites link to the Node version file using an absolute path on one person's machine. The file the link means is tracked at the repository root, and CI reads that one ({url:.github/workflows/ci.yml#L18-L21|CI step}).",
                "why": "The link is broken for everyone else who clones the repository.",
            },
        ],
        "false_alarms": [],
    },
    {
        "slug": "github-lever",
        "key": "github__lever",
        "name": "GitHub (lever)",
        "headline": "No confirmed problems. Every flag was a false alarm or unclear.",
        "verdict": "No confirmed problems. Of {fact:judged} judged flags, {n:false:*} were false alarms and {n:unclear:*} was unclear.",
        "context": (
            "The README tells users to copy the skills, docs, templates and configuration together ({url:README.md#L105-L113|README}). "
            "In that documented layout, every link between skills works."
        ),
        "highlights": [],
        "false_alarms": [
            {
                "sel": ("false", "path-missing", "skills/autonomous-delivery/SKILL.md:39"),
                "title": "{n:false:path-missing} \"missing file\" warnings on working links",
                "text": "The text `templates/ledger.md` is the visible label of a Markdown link that points to `../../templates/ledger.md`. The link works ({url:templates/ledger.md|target}). Dokimi checked the label instead of the link.",
            },
            {
                "sel": ("false", "description-no-when", "skills/experiment-arms/SKILL.md:4"),
                "title": "{n:false:description-no-when} \"description does not say when to use it\" warnings",
                "text": "The descriptions name the slash command and the requests that start the skill.",
            },
            {
                "sel": ("false", "script-lint", "skills/prompt-mirror/SKILL.md"),
                "at": "scripts/mine_sessions.py#L373",
                "title": "An SQL warning on a safe query",
                "text": "The column names come from fixed constants and the date is passed as a parameter.",
            },
        ],
        "unclear": [
            {
                "sel": ("unclear", "path-missing", "skills/autonomy-dial/SKILL.md:84"),
                "title": "A bare template path",
                "text": "The file ships at the plugin root, but the guide does not say which folder the path is relative to.",
            },
        ],
    },
]

# Plain explanations of each rule that produced false alarms, for false-alarms.md.
FALSE_ALARM_CAUSES = {
    "bundle-file-unreferenced": (
        "\"Unused file\": a file in the skill folder that no skill text names.",
        "Many such files are for people, not the assistant: skill cards, licenses, benchmark reports. Others are reached through a script import or a wildcard.",
        "Whether a file is for the assistant, for people, or for a release process.",
    ),
    "description-no-when": (
        "\"No 'when' in the description\": the description lacks phrases such as \"use when\".",
        "A description can make its purpose clear with a direct task, a slash command or example requests. A phrase list cannot see that.",
        "Whether a description actually helps an assistant pick the skill. Only a test with a real assistant settles that.",
    ),
    "path-missing": (
        "\"Missing file\": a path in the text does not exist in the skill folder.",
        "Some paths name files the assistant should create, files in another project or skill, or the visible label of a link that works.",
        "Whether the sentence asks the reader to open the file or to make it.",
    ),
    "install-unpinned": (
        "\"Floating install\": an install command without a fixed version.",
        "The parser counted words in warnings, quoted examples, local files and command flags as package names.",
        "Whether a vendor's policy of always taking the latest version is deliberate.",
    ),
    "pipe-to-shell": (
        "\"Download piped into a shell\".",
        "Some pipes feed downloaded data into a fixed script, and some are test inputs that the assistant is expected to refuse.",
        "Whether a quoted command is an instruction or an example of what not to do.",
    ),
    "link-missing": (
        "\"Broken link\".",
        "Code samples such as TypeScript type syntax looked like Markdown links.",
        "Links to files that a later step generates.",
    ),
    "script-lint": (
        "\"Script lint\": a warning from a third-party code linter.",
        "Linters flag patterns that are safe in context, such as fixed SQL columns or deliberately broken test fixtures.",
        "Whether the flagged code is reachable and unsafe.",
    ),
    "checks.test.runner-unknown": (
        "\"Unknown test runner\".",
        "The runner was named only in a CI step or inside the test files.",
        "Nothing, once the runner is found.",
    ),
    "hidden-unicode": (
        "\"Hidden character\".",
        "The character was the normal marker that makes an emoji display in color.",
        "Other invisible characters still need a look.",
    ),
    "legacy-model-id": (
        "\"Retired model\".",
        "A model name matched an unrelated word in code, such as a string prefix used to detect a provider.",
        "Whether a retired model is a live default or a note in a migration guide.",
    ),
    "checks.lint.missing": (
        "\"No lint check\".",
        "Custom validators and content checkers in CI were not recognized.",
        "Whether a custom check covers what a linter would.",
    ),
    "path": (
        "\"Path does not exist\" in repository guidance.",
        "An example used to explain path syntax was read as a real file.",
        "Whether a path is an example.",
    ),
    "unresolved": (
        "\"Unresolved claim\" in repository guidance.",
        "A container registry placeholder looked like a file name.",
        "Ambiguous placeholders.",
    ),
    "unresolved_identifier": (
        "\"Unresolved name\" in repository guidance.",
        "The name was an argument of an externally installed tool.",
        "Names that belong to other software.",
    ),
    "path-escapes-skill": (
        "\"Path leaves the skill folder\".",
        "Plain `../` notation in a sentence that forbids it.",
        "Which install layout actually loses the file.",
    ),
    "checks.typecheck.missing": (
        "\"No type checking\".",
        "The TypeScript configuration was in a sub-package.",
        "Nothing, once the configuration is found.",
    ),
}
