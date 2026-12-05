# F-003 Auth preflight before paid runs (feature)

**Seen:** an unauthenticated harness runs every scenario and reports a matrix of `E`; codex took 181 s to fail 11 times with retries.
**Design:** before the first scenario, run one zero-tool "say ok" call under the exact child env; on an auth error stop with: "claude-code is not signed in inside the isolated run: set CLAUDE_CODE_OAUTH_TOKEN or ANTHROPIC_API_KEY". Exit code distinct from a measured failure. `--no-preflight` to skip.
**Test:** fake harness binary that prints the Not-logged-in result; assert one call, clear message, specific exit code.
