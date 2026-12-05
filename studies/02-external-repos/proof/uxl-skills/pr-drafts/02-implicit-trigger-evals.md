# Add eval prompts that do not name the skill

Every prompt in skills/*/evals/evals.json starts "Use $<skill> to ...", so the evals check what a skill says once invoked, never whether an agent picks it. With the skill name removed, measured with Dokimi (catalog trigger-probe, real Claude Code, 33 requests):

| Model | Right skill loaded | Wrong skill loaded |
|---|---|---|
| Haiku | 27% | 6% |
| Sonnet | 76% | 18% |

Where requests went wrong (Dokimi catalog routing, 3 repeats): uxl-sycl-build-debug took 6 of its 12 requests (the rest went to uxl-onemath and uxl-onednn); a container/cgroup slowdown went to uxl-onetbb instead of uxl-performance-validation in 3 of 3 repeats.

Proposed:
1. One or two implicit prompts per skill (the 33 rewritten prompts are a starting set).
2. A boundary sentence in uxl-sycl-build-debug and the library skills: library-specific link or runtime errors start in the library skill; compiler, loader and device discovery in build-debug.
3. Checks for uncovered requirements (Dokimi eval skill-coverage: 158 of 264 requirements have a check; lowest uxl-onedal 15/31, uxl-sycl-build-debug 19/33; no skill checks its out-of-scope rule).
