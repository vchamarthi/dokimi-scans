# F-013 Novelty on a subscription: one flag for a valid judge setup (feature)

**Seen:** on claude-cli only Anthropic models are available, so novelty warns that the extractor and judge are the same model and the judge shares the answerer's vendor; the user has to pass six provider/model flags to get even that.
**Design:** `--subscription claude` (or auto-detect) picks answerer haiku, extractor opus, judge sonnet (three different models), and, when codex-cli is signed in, a cross-vendor judge; prints which validity warnings remain and why.
**Test:** provider-availability stub; assert the chosen trio and the remaining warnings.
