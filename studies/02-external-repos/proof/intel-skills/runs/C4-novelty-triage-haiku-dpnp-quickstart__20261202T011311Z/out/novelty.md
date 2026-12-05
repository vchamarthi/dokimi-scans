# Content novelty: skill:<checkouts>/intel-skills/skills/dpnp-quickstart

Model **haiku** (claude-cli), judged by **sonnet**. Artifact: 2179 tokens, 25 atoms (cap-spread:25), 25 probed. Extraction read the whole input; the atom cap probed 25 of the input's 81 atoms, spread over all of it (a stride of 3.24 atoms in document order).

## Triage

| check | value | read |
|---|---|---|
| dead tokens | 0.0895 | share of tokens no atom came from — upper bound on waste |
| protected spans | 19 | negations / gates / orderings; a shortening that drops one is not smaller, it is different |
| sole carriers | 45 | spans an edit must not lose |

## What the artifact adds

| scoring | added | already knew | degraded | still missing | n | K0 |
|---|---|---|---|---|---|---|
| lenient | 0.24 | 0.76 | 0.0 | 0.0 | 25 | 0.76 |
| strict | 0.52 | 0.44 | 0.0 | 0.04 | 25 | 0.44 |

## Which kind of knowledge was missing (strict)

| slice | atom kind/tag | already knew | added | degraded | n |
|---|---|---|---|---|---|
| kind | `contract` | 0.6 | 0.4 | 0.0 | 5 |
| kind | `proposition` | 0.4444 | 0.5556 | 0.0 | 18 |
| tag | `negative_constraint` | 0.7 | 0.3 | 0.0 | 10 |
| tag | `public` | 0.3846 | 0.6154 | 0.0 | 13 |
| tag | `rare_critical` | 0.2 | 0.6 | 0.0 | 5 |

Tag slices overlap and must not be summed. In the study public material was known about twice as often as this-stack contracts and the artifact's contribution ran the other way, so conceptual prose is the first thing to cut and the exact flag, threshold or ordering is the last. Two caveats: the judge is least reliable on `motif` and `edge` atoms (κ 0.558 / 0.605 against 0.714 on `proposition`), which shrinks differences rather than inventing them; and the `motif`-vs-`contract` boundary is the least reproducible part of the vocabulary (kappa 0.32-0.38 across labellers, against 0.52-0.73 on the tags), so read the shape rows as ordered/required content versus standalone claim.

## Which file carries it

Entry point only. **20%** of this artifact's words (331 of 1622) sit in bundled files that were not measured — rerun with `--include-resources` before quoting any rate as a property of the artifact. A further 601 words are in files not measured by default.

## Do the probes measure anything

- discrimination: 1 cell(s) over 1 distinct model(s): discrimination needs at least 3 *models* as respondents. Repeated runs of one model are repeated measurements of the same respondent, not more respondents — run `skill novelty items --probes …` over several models' probe runs.

Arms (lenient): `no_artifact` 0.76, `full` 1.0

## Where the tokens go

| label | spans | tokens | share |
|---|---|---|---|
| harmful | 0 | 0 | 0.0 |
| degraded | 0 | 0 | 0.0 |
| added | 6 | 262 | 0.1202 |
| unread | 0 | 0 | 0.0 |
| protected | 17 | 640 | 0.2937 |
| redundant | 13 | 529 | 0.2428 |
| still_missing | 0 | 0 | 0.0 |
| inert | 0 | 0 | 0.0 |
| unscored | 18 | 572 | 0.2625 |
| empty | 19 | 176 | 0.0808 |

## Dead weight (most expensive first)

- `s0010` 36 tok — dpnp quickstart / When to Use This Skill: - The user asks whether a NumPy hot path, one script or one function, can run on
  an Intel GPU, and how to check it sti
- `s0011` 20 tok — dpnp quickstart / When to Use This Skill: - The user needs to check a `dpnp` install, or which SYCL device will be used.
- `s0012` 20 tok — dpnp quickstart / When to Use This Skill: - The user wants to force the CPU (or one GPU), in code or without changing it.
- `s0031` 20 tok — dpnp quickstart / Implementation Guide: 1. **Confirm the environment** — install and print the device, as in Quick Start.
- `s0019` 13 tok — dpnp quickstart / When to Use This Skill: Do **not** use this skill — stick with NumPy — for:
- `s0013` 12 tok — dpnp quickstart / When to Use This Skill: - The user wants to compare `dpnp` against NumPy.
- `s0007` 6 tok — dpnp quickstart / When to Use This Skill: ## When to Use This Skill
- `s0030` 6 tok — dpnp quickstart / Implementation Guide: ## Implementation Guide
- `s0060` 6 tok — dpnp quickstart / Gotchas & Limitations: ## Gotchas & Limitations
- `s0069` 6 tok — dpnp quickstart / References: | File | Load it when |

Cost: 104 LLM calls, 181460 in / 37534 out, usd None.

> WARNING: atom extraction read the whole input, and the atom cap probes 25 of the input's 81 atoms, spread over all of it (a stride of 3.24 atoms in document order): rates are estimated from that sample; pass --all-atoms to probe every atom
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
