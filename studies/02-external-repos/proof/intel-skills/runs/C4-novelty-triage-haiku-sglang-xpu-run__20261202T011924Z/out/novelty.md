# Content novelty: skill:<checkouts>/intel-skills/skills/sglang-xpu-run

Model **haiku** (claude-cli), judged by **sonnet**. Artifact: 5953 tokens, 25 atoms (cap-spread:25), 25 probed. Extraction read the whole input; the atom cap probed 25 of the input's 245 atoms, spread over all of it (a stride of 9.8 atoms in document order).

## Triage

| check | value | read |
|---|---|---|
| dead tokens | 0.0279 | share of tokens no atom came from — upper bound on waste |
| protected spans | 47 | negations / gates / orderings; a shortening that drops one is not smaller, it is different |
| sole carriers | 107 | spans an edit must not lose |

## What the artifact adds

| scoring | added | already knew | degraded | still missing | n | K0 |
|---|---|---|---|---|---|---|
| lenient | 0.48 | 0.52 | 0.0 | 0.0 | 25 | 0.52 |
| strict | 0.84 | 0.12 | 0.0 | 0.04 | 25 | 0.12 |

## Which kind of knowledge was missing (strict)

| slice | atom kind/tag | already knew | added | degraded | n |
|---|---|---|---|---|---|
| kind | `contract` | 0.0 | 1.0 | 0.0 | 6 |
| kind | `proposition` | 0.2143 | 0.7143 | 0.0 | 14 |
| tag | `negative_constraint` | 0.0 | 1.0 | 0.0 | 6 |
| tag | `procedural` | 0.0 | 1.0 | 0.0 | 7 |
| tag | `public` | 0.5 | 0.5 | 0.0 | 6 |
| tag | `version_bound` | 0.0 | 1.0 | 0.0 | 7 |

Tag slices overlap and must not be summed. In the study public material was known about twice as often as this-stack contracts and the artifact's contribution ran the other way, so conceptual prose is the first thing to cut and the exact flag, threshold or ordering is the last. Two caveats: the judge is least reliable on `motif` and `edge` atoms (κ 0.558 / 0.605 against 0.714 on `proposition`), which shrinks differences rather than inventing them; and the `motif`-vs-`contract` boundary is the least reproducible part of the vocabulary (kappa 0.32-0.38 across labellers, against 0.52-0.73 on the tags), so read the shape rows as ordered/required content versus standalone claim.

## Which file carries it

Entry point only. **46%** of this artifact's words (2843 of 6247) sit in bundled files that were not measured — rerun with `--include-resources` before quoting any rate as a property of the artifact.

## Do the probes measure anything

- discrimination: 1 cell(s) over 1 distinct model(s): discrimination needs at least 3 *models* as respondents. Repeated runs of one model are repeated measurements of the same respondent, not more respondents — run `skill novelty items --probes …` over several models' probe runs.

Arms (lenient): `no_artifact` 0.52, `full` 1.0

## Where the tokens go

| label | spans | tokens | share |
|---|---|---|---|
| harmful | 0 | 0 | 0.0 |
| degraded | 0 | 0 | 0.0 |
| added | 12 | 1312 | 0.2204 |
| unread | 0 | 0 | 0.0 |
| protected | 41 | 2450 | 0.4116 |
| redundant | 5 | 212 | 0.0356 |
| still_missing | 0 | 0 | 0.0 |
| inert | 0 | 0 | 0.0 |
| unscored | 64 | 1830 | 0.3074 |
| empty | 25 | 149 | 0.025 |

## Dead weight (most expensive first)

- `s0030` 14 tok — sglang-xpu-run / Pre-flight: verify XPU is visible inside the container: ## Pre-flight: verify XPU is visible inside the container
- `s0048` 14 tok — sglang-xpu-run / Verify: readiness + warmup + smoke test, in one command: ## Verify: readiness + warmup + smoke test, in one command
- `s0046` 12 tok — sglang-xpu-run / Quickstart — serve one text-gen model: Launch (single GPU — for multi-GPU see below):
- `s0088` 12 tok — sglang-xpu-run / Quantization: what works, what silently fails: ## Quantization: what works, what silently fails
- `s0042` 10 tok — sglang-xpu-run / Quickstart — serve one text-gen model: ## Quickstart — serve one text-gen model
- `s0103` 9 tok — sglang-xpu-run / Speculative decoding, multimodal: ## Speculative decoding, multimodal
- `s0137` 8 tok — sglang-xpu-run / What this skill does NOT cover: ## What this skill does NOT cover
- `s0010` 6 tok — sglang-xpu-run / CUDA → XPU cheat sheet: ## CUDA → XPU cheat sheet
- `s0035` 6 tok — sglang-xpu-run / Why each container flag: ## Why each container flag
- `s0080` 6 tok — sglang-xpu-run / SGLang flag rationales: ## SGLang flag rationales

Cost: 107 LLM calls, 385340 in / 60892 out, usd None.

> WARNING: atom extraction read the whole input, and the atom cap probes 25 of the input's 245 atoms, spread over all of it (a stride of 9.8 atoms in document order): rates are estimated from that sample; pass --all-atoms to probe every atom
> WARNING: atoms were not checked against the spans they came from (--no-verify): `faithfulness` is empty, so distortion by the extractor is unbounded for this run
> WARNING: content categories were not judged (--no-classify)
> WARNING: span citations were not confirmed (--no-confirm-carriers): the span views report the extractor's citation as given
> WARNING: the judge and the answerer are both anthropic models: a judge can favour answers of its own vendor; pass a --judge-model of another vendor
> WARNING: tier `triage` forfeits: `added` is a rate over the sample of extracted atoms the cap kept, not over every atom: usable as a sign, not as a figure, and not comparable with another artifact's; pass --all-atoms for the full sweep
> WARNING: tier `triage` forfeits: atoms are not checked against the spans cited for them, so no span colour is confirmed
> WARNING: tier `triage` forfeits: atoms are not checked against the spans they were extracted from, so `faithfulness` is empty and distortion is unbounded
> WARNING: tier `triage` forfeits: content categories are not judged, so `harmful_conflicting` is unmeasured -- the one category that can make an artifact worse than nothing
> WARNING: tier `triage` forfeits: no paraphrase probe, so a `redundant` verdict is unprotected against the model matching the artifact's own wording
> WARNING: tier `triage` forfeits: no reversal probe, so planted-inversion resistance is unmeasured
> WARNING: tier `triage` forfeits: no shortening candidates are scored, so nothing here says what could be cut

## Read this with

- Rates are paired per probe; trust signs and rankings, not second decimals. Two independent judges agreed 0.664 on the 6-way verdict scale and 0.852 on the correct-ish binary collapse, so every rate is reported under both scorings.
- `frac_carrying_nothing` is an upper bound on dead weight, and is only a property of the artifact when `spans.capped_atom_set` is false. Three extractors agreed on which spans carry knowledge (Jaccard 0.87-0.99), so it is not mostly unformalizable knowledge; a capped atom set, however, inflated it tenfold in the study.
- Novelty is a property of the (artifact, model) pair. Do not compare across models.
- Per-atom-kind and per-tag rates are labels, not measurements. With extraction held fixed, two independent relabellings reproduced the tag rates to within 0.08 (six of nine tags at kappa 0.52-0.73), so tag slices are quotable; `rare-critical` (0.39-0.45) and `temporal` are not, and the 5-way atom `type` vocabulary agrees at only 0.32-0.38. Gate on the protection tags (`routing`, `negative-constraint`, `version-bound`) or on nothing; report shape slices without gating on them.
- Per-artifact `added` is a profile, not a ranking: the cross-artifact ranking destabilizes below a 0.75 probe budget, so keep any `added` gate soft.
