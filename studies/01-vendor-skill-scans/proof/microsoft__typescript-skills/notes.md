# microsoft/typescript-skills

Four guides contain floating installs. One warning reverses a direct instruction to avoid fetching a compiler.

[Scanned commit 479d4dd7022e](https://github.com/microsoft/typescript-skills/tree/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80) · [Command receipts](commands.json) · [Every verdict](verdicts.json)

4 real, 3 false, 0 unclear, 5 informational. Static eval repeats the catalog findings and has no additional shared finding.

The two root guidance claims resolve. The plugin ships six skill files, including a stub that AGENTS.md distinguishes from the five implemented skills. No vendored command was executed.

- **False** — The guide explicitly prohibits including parent directories in the user’s project. The bare parent-directory notation names no bundled resource. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-build-references/SKILL.md#L56)
- **Real** — The guide fetches a workspace-reference checker with npx --yes and supplies no package version. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-build-references/SKILL.md#L22)
- **Real** — The instructions request the latest TypeScript and install @types/node without a version. New setups can receive different releases. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-project-setup/SKILL.md#L10)
- **False** — “How to set up a new TypeScript project” identifies a specific user task in its entirety. A literal “when” adds no targeting information. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-project-setup/SKILL.md#L3)
- **Real** — Both publication checkers are invoked through npx --yes without a package version. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-publish-types/SKILL.md#L264)
- **False** — The text explicitly prohibits the bare interactive npx command that the warning recommends pinning. It asks the reader to find the local compiler without fetching. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-strict/SKILL.md#L13)
- **Real** — The migration instructions fetch patch-package using npx -y without a version. The aggregate also names tsc, which line 83 checks after the documented frozen install. [Source](https://github.com/microsoft/typescript-skills/blob/479d4dd7022e9a3a1567591f71ad22f5b0f7fa80/plugins/typescript/skills/typescript-update/SKILL.md#L36)
