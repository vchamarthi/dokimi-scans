# Sharpen the boundaries between overlapping skills

Measured with Dokimi on the 44 prompts in the skills' own evals (catalog routing over all 35 descriptions, Haiku, 3 repeats; catalog trigger-probe, real Claude Code, Sonnet):

| Skill | Routing | Real loads | Where the rest went |
|---|---|---|---|
| ai-inference-deploy | 11/30 | 3/10 | llamacpp-xpu-run, vllm-xpu-bench, openvino-gpu-run, model-can-it-fit, or no skill |
| dpnp-quickstart | 3/9 | 1/3 | dpnp-troubleshooting, dpnp-migration |
| dpnp-troubleshooting | 4/9 | 2/3 | dpnp-quickstart |
| dpnp-memory | 6/9 | 2/3 | dpnp-quickstart |

Nine other skills scored at or near 100%.

Proposed:
1. ai-inference-deploy: say in its description when it, rather than a specific run/bench skill, is the entry point; or list the specific skills as acceptable in its evals.
2. One boundary sentence each for dpnp-quickstart / dpnp-troubleshooting / dpnp-memory (device discovery and CPU-vs-GPU speed questions belong to one of them, not all three).
3. Trigger evals for the 23 skills that have none.

## Tried 2 Dec 2026, not opened
Branch `dpnp-device-boundaries` on the fork (pushed, no PR): one owner per device question in the three dpnp descriptions. Routing, Haiku, 3 repeats, same 44 queries: fork main 98/132 (dpnp 57/72), branch 100/132 (dpnp 58/72). That is noise, so no PR. The remaining dpnp misses are prompts whose expected skill disagrees with any single rule (two device-pinning prompts labelled quickstart vs troubleshooting); fixing them needs the maintainers to settle the labels, not the descriptions. 5 of 8 ai-inference-deploy misses are reasonable picks of a downstream skill (GGUF → llamacpp-xpu-run, "how fast" → vllm-xpu-bench); those evals should accept alternatives (Dokimi supports acceptable alternative skills per query since #915).
Provenance: runs C5 and C5a record the SHA of a different local checkout; the trees measured were fork main 4f3bd33 and the branch commit on top of it.
