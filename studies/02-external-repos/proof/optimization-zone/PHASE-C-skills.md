# optimization-zone, Phase C (the vllm-xeon-cpu skill), 2 Dec 2026

Measured with Dokimi (intel/dokimi main, pinned), Claude Code 2.1.333. 4 on-topic requests, 2 off-topic (vLLM on NVIDIA, NumPy on AMD).

| Step | What | Result |
|---|---|---|
| C1 | Real Claude Code, Sonnet, skill as shipped (folder `skill/`) | Loaded for 4/4 on-topic, 0/2 off-topic. Claude Code lists it as **"skill"** (the folder name), loads it as vllm-xeon-cpu. Dokimi marked the run invalid ("not listed") - Dokimi bug B-012. |
| C2 | Same, folder renamed to `vllm-xeon-cpu/` | 4/4, 0/2, listed under its own name |
| C3 | What the skill adds over Haiku's own knowledge (triage: 25 of 64 statements probed) | Haiku already knew 76% of the probed statements; 24% new to it (72% if graded strictly); nothing made answers worse; 17% of tokens judged dead weight. Sign only: triage tier, Sonnet both wrote and graded the key. |

## Findings
1. **The folder name does matter, but not for loading.** It loads fine; it shows up as `/skill` in Claude Code's list, and any second skill shipped the same way (`<tool>/skill/`) would collide under the same name. The repo's layout invites this for every future skill.
2. **It triggers cleanly** on Sonnet: right requests in, near-miss requests out.
3. **About a quarter of it is new to a small model**; the rest restates what Haiku knows. A full (non-triage) run would show what to cut.

## Proposed change (PR draft, not opened)
- Rename `software/vllm/skill/` to `software/vllm/vllm-xeon-cpu/` (or document "install as vllm-xeon-cpu"), and set the convention for future skills.
