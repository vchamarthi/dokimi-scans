# Glossary

| Term | Meaning |
|---|---|
| **AI coding assistant** | A tool such as Claude Code, Codex, Copilot or Cursor that writes and edits code from plain-language requests. |
| **Skill** | A `SKILL.md` file, often with helper files, that teaches the assistant one task. The assistant decides when to load it from its short description. |
| **Frontmatter** | The block at the top of a skill between `---` lines. It holds the name and description. If it's malformed, the skill can't load. |
| **Guidance file** | `AGENTS.md`, `CLAUDE.md`, Copilot instructions or a rules file that tells the assistant how a project works. |
| **Catalog** | A repository that publishes many skills, such as NVIDIA's or OpenAI's. |
| **Pinned commit** | One exact version of a repository, identified by its commit ID. It makes a check repeatable. |
| **Finding** | Something Dokimi flags. |
| **Real / false alarm / unclear** | A person's verdict on a finding. See [how we judged](how-we-judged.md). |
| **Occurrence** | One place a finding appears. The same problem copied into three places counts as three occurrences. |
| **Unpinned install** | An install with no version, such as `pip install torch`. It can break when a new release ships. |
| **Pipe to shell** | Downloading a script and running it in one step, such as `curl ... \| sh`. If the site is compromised, the attacker's code runs. |
| **Retired model** | An AI model the provider has switched off. Code that defaults to one stops working. |
| **Reach** | Whether the assistant actually reads a guidance file when it works in that folder. |
| **Routing** | Whether the assistant picks the right skill for a request. |
| **Real loading** | Whether a real assistant session loads a skill by itself, without being told to. |
| **Docs as context** | Giving the assistant the project's docs and checking whether its answers improve. |
| **Arms** | The setups being compared, for example "no docs" against "with docs". |
| **Baseline** | The setup with no help, used for comparison. |
| **Headroom** | How much room an answer has to improve. If the assistant already answers well with no help, docs can't show much gain. |
| **Leak** | When a test question gives away its own answer, which makes a score look better than it is. |
| **p-value** | How likely a difference this size is to come from chance. Above about 0.05, treat the difference as unproven. |
| **Free scan** | Dokimi's checks that read files only and call no AI model. |
| **CI** | Continuous integration: checks that run automatically on every change, such as GitHub Actions. |
