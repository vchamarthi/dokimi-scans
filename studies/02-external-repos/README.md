# Study 2: Dokimi on 15 outside repositories

<!-- generated:begin (tools/build.py) -->
**Answer: instruction files mostly reach Claude Code as intended, but skills often fail to load on their own and documentation pages did not measurably improve answers.**

- **267 of 267** expected guidance loads seen across 7 repos with nested AGENTS.md files (expected = this study's rule: a file should load when work starts in or touches its folder, and nowhere else; Dokimi reports the raw matrix).
- **0 of 5**: start points where uxl-skills' main AGENTS.md reached Claude Code (fixed by a one-line import).
- **9 of 33** (Haiku) vs **25 of 33** (Sonnet): requests where Claude Code loaded the right uxl-skills skill on its own.
- **0 of 3** doc sets measurably improved Haiku's answers (optimization-zone 77.8 → 77.3; oneDNN 71.0 → 68.4; oneTBB 74.1 → 76.4; scores out of 100).
<!-- generated:end -->

[Results table](results.md) · [One page per repo](repos/) · [What it found wrong in Dokimi](dokimi-improvements.md) · [Raw proof](proof/)

## The question

Open-source projects now ship instruction files for AI coding assistants: `AGENTS.md`, `CLAUDE.md`, Copilot instructions, and skills (folders with a `SKILL.md` the assistant can load when a request matches). Writing these files is easy. Knowing whether they work is not.

[Dokimi](https://github.com/intel/dokimi) is an open-source command-line tool that measures this. This study pointed it at 15 repositories it had never seen and asked three things:

1. **Does the guidance reach the assistant?** This is **reach**: Dokimi plants a hidden marker in each instruction file, starts the assistant from different folders, and asks it which markers it can see. A file "reaches" the assistant if its marker comes back.
2. **Does the right skill load?** Two measurements. **Routing**: a model sees only the skills' one-paragraph descriptions and picks one for each request; this is cheap and tests the descriptions alone. **Real loading**: the real assistant gets the request with the skills installed, and Dokimi records which skill, if any, it actually loads.
3. **Do the docs help the answers?** This is **docs as context**: the same questions are answered in two **arms** (two versions of the same run that differ in one thing). The baseline arm has no docs; the docs arm gets the best-matching passages. A stronger model grades every answer against the docs.

## What ran

- **Free checks on all 15 repos**, before any model call: `repo scan` (do the paths and names in the guidance exist?), `repo inspect` (which assistants read which file), `repo budget` (how much text loads at start), and `catalog check` (a lint for skills) on the three skills repos.
<!-- generated-ran:begin (tools/build.py) -->
- **Paid measurements on 12 repos**: reach on 8, routing on 2, real loading on 3, eval coverage on 8 skills of 1 repo, **novelty** on 4 skills (how much of a skill the model did not already know: statements sampled from the skill are asked with and without it), and docs as context on 3 doc sets, each run 3 times.
- **Assistant measured**: Claude Code 2.1.333, with the Haiku and Sonnet models. Sonnet graded answers where grading was needed.
<!-- generated-ran:end -->
- **Pinned**: each repository at one commit (listed on its page), and Dokimi at [intel/dokimi](https://github.com/intel/dokimi) commit `f310d2873afa004d9e5ffc621fffc540a016f117` for every run.
- **Every run is kept**: exact command, versions, full output, and a short report, under [proof/](proof/).

<!-- generated-costs:begin (tools/build.py) -->
67 runs in all. Claude Code reported $9.09 for the reach and real-loading runs; the other commands made 1,612 model calls and recorded no price.
<!-- generated-costs:end -->

## What we found

<!-- generated-findings:begin (tools/build.py) -->
1. **Nested AGENTS.md layouts work in Claude Code.** In 7 IntelPython and UXL repos, every folder's file loaded when work started in or touched that folder, and never elsewhere (267 of 267 expected loads, counting 21 where the model miscopied one character of the marker). See [results](results.md) and, for example, [oneDAL](repos/oneDAL.md).
2. **One repo's main instruction file never reached Claude Code.** uxl-skills' CLAUDE.md mentions AGENTS.md without importing it, so AGENTS.md loaded at 0 of 5 start points. A free Dokimi check warned about it before any paid run; the paid run confirmed it. Fix: one line. See [uxl-skills](repos/uxl-skills.md).
3. **Skills load on their own far less often than their authors may expect.** uxl-skills: 9 of 33 with Haiku, 25 of 33 with Sonnet. intel/skills: 31 of 44 with Sonnet. The uxl-skills evals name their skill in every prompt, so they cannot catch this. See [uxl-skills](repos/uxl-skills.md), [intel-skills](repos/intel-skills.md).
4. **Overlapping skills take each other's requests, and description edits help only a little.** A boundary sentence lifted uxl-skills routing from 87 to 93 of 99, but real loading stayed flat (25 vs 24 of 33). A dpnp boundary fix in intel/skills moved routing 98 to 100 of 132: noise, so no pull request. See [uxl-skills](repos/uxl-skills.md#results), [intel-skills](repos/intel-skills.md#results).
5. **Docs as context gave no measurable gain in 3 doc sets, and single runs mislead.** One oneDNN run alone showed -5.6 points with p = 0.025; pooled over 3 runs the per-question sign test gave p = 0.34. See [oneDNN](repos/oneDNN.md), [oneTBB](repos/oneTBB.md), [optimization-zone](repos/optimization-zone.md).

The study also found 4 bugs, 6 gaps and 7 feature ideas for Dokimi itself; see [Dokimi improvements](dokimi-improvements.md).
<!-- generated-findings:end -->

## What it means

- **Check the wiring, not only the words.** The most useful finding was not about what a file says but whether it loads at all. A free check caught it; a few cents of probes confirmed it.
- **Skills need trigger tests.** If every eval prompt names its skill, the evals pass even when the skill never loads by itself. Prompts without the skill name are the test that matters, and they should be run on the smaller models people use too.
- **Overlap is a labelling question.** When two skills both fit a request, editing descriptions moves the numbers only a little. Maintainers need to decide which skill owns which request, or let the evals accept either.
- **Docs in context are not free wins.** Adding relevant pages did not raise answer quality on questions a model already answers well. To show value, a doc set needs questions only it can answer, and enough repeats to rule out noise.
- **Three small upstream pull requests came out of this**: one line that loads AGENTS.md in Claude Code, trigger prompts plus one boundary sentence for the uxl skills, and a folder rename for the optimization-zone skill. All three were open, with no decision yet, when checked on 5 Dec 2026.

## Limits

<!-- generated-limits:begin (tools/build.py) -->
- **Small samples.** Real-loading runs asked each request once (33 or 44 requests). Docs runs used 9 to 16 questions, 3 times each. Novelty runs were quick triage samples of 25 statements.
- **Not significant where it says so.** None of the 3 docs results is statistically significant (sign test p = 0.34, 0.51, 1.00). In 2 cases a single run looked significant and the repeats did not hold it up.
<!-- generated-limits:end -->
- **One assistant.** Only Claude Code was measured. A Codex run was attempted and failed to sign in inside Dokimi's isolated setup, so Codex results are absent. Copilot was not measured.
- **Model-graded.** Docs answers and eval coverage were judged by a model (Sonnet), not by people. Coverage is labelled by Dokimi itself as an estimate.
- **No real coding tasks.** A planned phase that would have had the assistant fix real bugs in mkl_umath, dpnp, scikit-learn-intelex and oneDAL was parked: those libraries need an x86 Linux machine.
- **One snapshot.** Each repo at one commit, one Claude Code version, early December 2026. Results can change with either.
- **Prices are partial.** Claude Code reports a price for reach and real-loading runs. Dokimi's other commands record only call counts, so no single total cost exists.

## Terms

- **Reach**: whether an instruction file is actually loaded into the assistant's context, measured with hidden markers.
- **Routing**: which skill a model picks when it sees only the skill descriptions. Cheap; tests the descriptions.
- **Real loading**: which skill the real assistant loads when given a request with the skills installed.
- **Novelty**: the share of a skill's statements the model could not already answer without the skill.
- **Docs as context**: giving the assistant passages from documentation while it answers, and comparing with no docs.
- **Arms**: the variants of one run that differ in a single thing, such as no docs (baseline) versus docs.
- **Headroom**: whether the baseline already scores so high that the docs have nothing left to add. Dokimi flags such questions.
- **Leak**: whether a question gives away its own answer, which would make the docs look useless or the baseline look too good.

## How the pages are built

`results.md` and every file in `repos/` are written by [tools/build.py](tools/build.py), as are the marked blocks at the top of this README. It reads the run outputs in `proof/` and computes every figure; nothing is typed in by hand. Run `python3 tools/build.py` to rebuild, or `python3 tools/build.py --check` to also print the figures for comparison with the lab notes in `proof/`. Pull request states are the one exception: they were checked by hand on 5 Dec 2026 and are listed at the top of the script.
