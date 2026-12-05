# G-002 Codex cannot use a ChatGPT login in isolated runs (gap)

**Seen:** `repo reach --harness codex` on mkl-service: 401 "Missing bearer" in every scenario.
**Evidence:** mkl-service/runs/B2-reach-codex__20261201T220325Z.
**Cause:** the codex profile sets a scratch CODEX_HOME and forwards only CODEX_API_KEY. A ChatGPT sign-in lives in ~/.codex/auth.json, which is not in the scratch home.
**Design:** opt-in flag `--harness-auth subscription` that copies only the auth file (never config, skills, memory) into the scratch CODEX_HOME, read-only, recorded in the run's isolation block as "operator auth carried, settings not". Same flag for Claude would map to the OAuth token. Default stays isolated.
**Test:** fake CODEX_HOME with an auth.json and a config.toml; assert only auth.json is copied and the isolation record says so.
