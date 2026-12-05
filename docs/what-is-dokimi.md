# What is Dokimi?

AI coding assistants such as Claude Code, Codex, Copilot and Cursor read instruction files written by people:

- **Skills.** A `SKILL.md` file teaches the assistant one task, such as "deploy a model" or "write release notes".
- **Guidance files.** `AGENTS.md`, `CLAUDE.md`, Copilot instructions and rules files tell the assistant how a project works.
- **Docs.** These are pages the assistant may read for answers.

These files are written once and then trusted. Nobody notices when one is broken, never loads, or doesn't help.

[Dokimi](https://github.com/intel/dokimi) is an open-source command-line tool that tests these files, the way a test suite tests code.

## Two kinds of check

| Kind | Cost | What it answers | Example |
|---|---|---|---|
| **Free checks** | $0, no AI model | Is the file itself correct? | A skill links to a file that doesn't exist |
| **Measurements** | A few dollars, calls a real assistant | Does the file actually reach and help the assistant? | The assistant never opens `AGENTS.md` |

## The free checks used here

| Command | What it does |
|---|---|
| `dokimi catalog check` | Reads every skill. Finds skills that can't load, broken links, unpinned installs, risky "download and run" steps, and descriptions that don't say when to use the skill. |
| `dokimi repo scan` | Checks that files, commands and links named in guidance files really exist. |
| `dokimi repo budget` | Shows how much guidance text the assistant loads at the start, and what it skips. |
| `dokimi repo inspect` | Lists the checks and instructions Dokimi recognizes in the repository. |
| `dokimi catalog formats` | Lists which kinds of skill, rule and plugin files are present. |
| `dokimi catalog eval --tier static` | Records an inventory and validation receipt for every skill, without running anything. |

## The measurements used here

| Measurement | Question |
|---|---|
| **Reach** | When the assistant works in a folder, does it actually read the guidance file meant for it? |
| **Routing** | Given a request, does the assistant pick the right skill? |
| **Real loading** | Does a real assistant session load the skill on its own? |
| **Docs as context** | Do the docs improve the assistant's answers to questions about the project? |

## Try it

```bash
pip install "dokimi==0.2.0"
```

```bash
dokimi catalog check --root . --kind skills
```

To run it on every pull request, see [Add Dokimi to your CI](../add-to-ci/).
