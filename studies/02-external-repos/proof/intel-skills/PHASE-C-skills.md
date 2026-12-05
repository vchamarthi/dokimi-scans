# intel/skills, Phase C, 2 Dec 2026

Measured with Dokimi (intel/dokimi main, pinned), Claude Code 2.1.333. Queries: the 44 prompts in the 12 skills that ship evals.json (none name their skill, unlike uxl-skills). 23 of 35 skills have no evals and only compete.

| Step | What | Result |
|---|---|---|
| C1 | Word-overlap floor (free) | dpnp-troubleshooting attracts 3 sibling queries |
| C2 | Skill choice from all 35 descriptions, Haiku, 3 repeats (132 calls) | 74% correct; 94% agreement across repeats |
| C3 | Real Claude Code, Sonnet, 10 turns (45 runs) | **70% loaded the right skill**, 20% a different one |
| C4 | What the skill adds over Haiku (triage: 25 statements sampled per skill; Opus wrote the key, Sonnet graded) | dpnp-quickstart 24% new (79% of its words read); mkl-extension-advisor 68% new (only 30% of its words read: entry file only); sglang-xpu-run 48% new (54% read). Signs, not figures. |

Per skill (C2 routing / C3 real loads): 9 skills at or near 100%. Weak:
- **ai-inference-deploy 11/30, 3/10.** It is an umbrella skill; requests went straight to the specific skill (llamacpp-xpu-run, vllm-xpu-bench, openvino-gpu-run, model-can-it-fit) or to none. Either acceptable by design, or the umbrella's description should say when it, not the specific skill, is the entry point. Its evals should list acceptable alternatives.
- **dpnp-quickstart 3/9, 1/3; dpnp-troubleshooting 4/9, 2/3; dpnp-memory 6/9, 2/3.** The three dpnp skills take each other's requests (device discovery, CPU-vs-GPU speed, behaviour differences).

## Findings
1. Skills with a narrow topic (dpnp-io, dpnp-random, linalg-fft, mkl-extension-advisor, onetbb-quickstart, openvino-gpu-run) route and load reliably.
2. The dpnp "quickstart / troubleshooting / memory" boundary is blurred; same pattern as uxl-skills' build-debug vs library skills.
3. dpnp-quickstart mostly restates what a small model knows (76% already known); mkl-extension-advisor looks mostly new (68%), but only its entry file was read; sglang-xpu-run about half new. Not comparable with optimization-zone's run, which used Sonnet as the key writer.
4. 23 skills have no evals at all, so none of them can be routed-tested from the repo's own data.

## Proposed changes (PR drafts, not opened)
- Boundary sentences for the three dpnp skills, and for ai-inference-deploy vs the specific run/bench skills.
- Accept alternatives in ai-inference-deploy evals.
- Trigger evals for the 23 skills without any.
