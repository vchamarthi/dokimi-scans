# B-012 trigger-probe calls a working skill "not listed" when its folder name differs from its name (bug)

**Seen:** optimization-zone ships `software/vllm/skill/SKILL.md` with `name: vllm-xeon-cpu`. Claude Code 2.1.333 lists it as `skill` and loads it as `vllm-xeon-cpu` (4/4 loads). Dokimi compares the listing with frontmatter names only and returns status "invalid: skill not listed", exit 1.
**Evidence:** optimization-zone/runs/C1-trigger-as-shipped-folder-skill__* vs C2-trigger-folder-renamed__*.
**Fix:** map each catalog skill to both its folder name and its frontmatter name when matching the listing; report "listed under folder name X" as a warning (it is a real usability issue and a collision risk), not an invalid run. `catalog check` should say the same thing with the measured consequence.
**Test:** fixture catalog with folder != name; stub listing with the folder name; assert status ok + warning.
