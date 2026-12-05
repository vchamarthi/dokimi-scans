# Name the vLLM skill's folder after the skill

`software/vllm/skill/SKILL.md` declares `name: vllm-xeon-cpu`, but its folder is `skill`. Measured with Dokimi (catalog trigger-probe, Claude Code, Sonnet): the skill loads (4 of 4 on-topic requests, 0 of 2 near-miss), but Claude Code lists it as `skill`, the folder's name. A second skill added the same way would install under the same name and collide.

Change: rename `software/vllm/skill/` to `software/vllm/vllm-xeon-cpu/` and update links; state the folder = name rule for future skills.
