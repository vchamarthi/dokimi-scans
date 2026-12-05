# B-001 reach drops CLAUDE_CODE_OAUTH_TOKEN (bug)

**Seen:** `repo reach` on mkl-service with a valid subscription token in the environment: every scenario `E`, trace says "Not logged in · Please run /login", apiKeySource none.
**Evidence:** mkl-service/runs/B0-reach-smoke__20261201T220217Z (fail) vs B0-reach-smoke__20261201T220237Z (pass with lab profile).
**Cause:** `dokimi/repos/profiles/claude-code.yaml` env_allow lists ANTHROPIC_API_KEY and Bedrock vars but not CLAUDE_CODE_OAUTH_TOKEN. The rest of Dokimi already treats it as a credential (`llm_cli.CLAUDE_ENV_KEEP`, `agent_sandbox` allowlist), so this profile is the odd one out. Any profile-driven command (repo reach, skill-reach, repo run on host) is affected.
**Fix:** add `CLAUDE_CODE_OAUTH_TOKEN` to env_allow in claude-code.yaml. One line.
**Test:** unit test that `load_profile("claude-code").env(dir)` keeps the token name when set; a test that every credential name in `CLAUDE_ENV_KEEP` is in the profile allowlist, so the two lists cannot drift again.
**Also:** with the token missing the run still exits after N scenarios of errors; see F-003.
