# uxl-skills, Phase C (skills), 1-2 Dec 2026

Measured with Dokimi (intel/dokimi main, pinned), Claude Code 2.1.333. Query set: the 33 prompts in the skills' own evals.json, with the explicit "Use $skill to" removed (all 33 named their skill, so as written they only test explicit invocation).

| Step | What | Result |
|---|---|---|
| C1 | Word-overlap floor (free) | 5 skills pulled 1-2 sibling queries each |
| C2 | Skill choice from the 8 descriptions, Haiku, 3 repeats (99 calls) | 88% correct; 98% agreement across repeats |
| C3 | Real Claude Code, Haiku, max 3 turns | invalid: 23/33 runs hit the turn limit (Dokimi default) |
| C3b | Real Claude Code, Haiku, max 10 turns | **27% of requests loaded the right skill**; 6% loaded a wrong one |
| C3c | Real Claude Code, Sonnet, max 10 turns | **76% loaded the right skill**; 18% loaded a wrong one |
| C4 | Do the evals check what each skill asks for (Sonnet, 8 skills) | 158 of 264 skill requirements (60%) are named by some eval check |

## Findings
1. **With Haiku, the skills mostly do not load on their own** (27%); with Sonnet they do (76%). Descriptions are long keyword lists; Haiku does not act on them. Worth testing a short "Use when ..." first sentence per skill.
2. **uxl-sycl-build-debug overlaps the library skills.** In routing it got only 6 of 12 of its own queries; a oneMath link error went to uxl-onemath, a oneDNN runtime crash to uxl-onednn. Both answers are defensible: the catalog should state the boundary (library skill first, build-debug for compiler/loader issues) or the evals should accept either.
3. **uxl-performance-validation** lost its container/cgroup query to uxl-onetbb 3 of 3 times.
4. **Evals test explicit invocation only.** Every eval prompt names its skill, so the repo's own eval run can never catch a skill that fails to trigger (finding 1).
5. **Coverage gaps:** uxl-onedal 15/31, uxl-sycl-build-debug 19/33; uxl-onednn has no check for any of its 3 trigger requirements; no skill checks its out-of-scope rule. Candidate checks per skill are in each C4 run's coverage.json.

## Proposed changes (PR drafts, not opened)
- Add implicit-trigger evals (prompts without the skill name), one per skill at least.
- Clarify the build-debug vs library-skill boundary in both descriptions.
- Add checks for uncovered must-hold rules, starting with uxl-onedal.
- Import AGENTS.md from CLAUDE.md (Phase B).
