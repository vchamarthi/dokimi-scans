# Content novelty: skill:<checkouts>/intel-skills/skills/mkl-extension-advisor

Model **haiku** (claude-cli), judged by **sonnet**. Artifact: 2524 tokens, 25 atoms (cap-spread:25), 25 probed. Extraction read the whole input; the atom cap probed 25 of the input's 127 atoms, spread over all of it (a stride of 5.08 atoms in document order).

## Triage

| check | value | read |
|---|---|---|
| dead tokens | 0.023 | share of tokens no atom came from — upper bound on waste |
| protected spans | 21 | negations / gates / orderings; a shortening that drops one is not smaller, it is different |
| sole carriers | 58 | spans an edit must not lose |

## What the artifact adds

| scoring | added | already knew | degraded | still missing | n | K0 |
|---|---|---|---|---|---|---|
| lenient | 0.68 | 0.32 | 0.0 | 0.0 | 25 | 0.32 |
| strict | 0.76 | 0.12 | 0.0 | 0.12 | 25 | 0.12 |

## Which kind of knowledge was missing (strict)

| slice | atom kind/tag | already knew | added | degraded | n |
|---|---|---|---|---|---|
| kind | `contract` | 0.1667 | 0.6667 | 0.0 | 12 |
| kind | `proposition` | 0.1111 | 0.8889 | 0.0 | 9 |
| tag | `local` | 0.0 | 1.0 | 0.0 | 6 |
| tag | `negative_constraint` | 0.2222 | 0.7778 | 0.0 | 9 |
| tag | `procedural` | 0.0909 | 0.7273 | 0.0 | 11 |

Tag slices overlap and must not be summed. In the study public material was known about twice as often as this-stack contracts and the artifact's contribution ran the other way, so conceptual prose is the first thing to cut and the exact flag, threshold or ordering is the last. Two caveats: the judge is least reliable on `motif` and `edge` atoms (κ 0.558 / 0.605 against 0.714 on `proposition`), which shrinks differences rather than inventing them; and the `motif`-vs-`contract` boundary is the least reproducible part of the vocabulary (kappa 0.32-0.38 across labellers, against 0.52-0.73 on the tags), so read the shape rows as ordered/required content versus standalone claim.

## Which file carries it

Entry point only. **69%** of this artifact's words (3475 of 5005) sit in bundled files that were not measured — rerun with `--include-resources` before quoting any rate as a property of the artifact. A further 336 words are in files not measured by default.

## Do the probes measure anything

- discrimination: 1 cell(s) over 1 distinct model(s): discrimination needs at least 3 *models* as respondents. Repeated runs of one model are repeated measurements of the same respondent, not more respondents — run `skill novelty items --probes …` over several models' probe runs.

Arms (lenient): `no_artifact` 0.32, `full` 1.0

## Where the tokens go

| label | spans | tokens | share |
|---|---|---|---|
| harmful | 0 | 0 | 0.0 |
| degraded | 0 | 0 | 0.0 |
| added | 17 | 911 | 0.3609 |
| unread | 0 | 0 | 0.0 |
| protected | 14 | 575 | 0.2278 |
| redundant | 5 | 194 | 0.0769 |
| still_missing | 0 | 0 | 0.0 |
| inert | 0 | 0 | 0.0 |
| unscored | 30 | 786 | 0.3114 |
| empty | 13 | 58 | 0.023 |

## Dead weight (most expensive first)

- `s0001` 6 tok — MKL extension advisor: # MKL extension advisor
- `s0013` 6 tok — MKL extension advisor / When to Use This Skill: ## When to Use This Skill
- `s0029` 6 tok — MKL extension advisor / Implementation Guide: ## Implementation Guide
- `s0031` 6 tok — MKL extension advisor / Implementation Guide: | Call site | Surface |
- `s0059` 6 tok — MKL extension advisor / Gotchas & Limitations: ## Gotchas & Limitations
- `s0071` 6 tok — MKL extension advisor / References: | File | Load it when |
- `s0014` 5 tok — MKL extension advisor / When to Use This Skill: Use this skill when:
- `s0021` 4 tok — MKL extension advisor / Quick Start: ## Quick Start
- `s0049` 4 tok — MKL extension advisor / Performance: ## Performance
- `s0070` 3 tok — MKL extension advisor / References: ## References

Cost: 105 LLM calls, 191218 in / 43823 out, usd None.

> WARNING: 69% of this artifact's words are in bundled files that were not measured (--include-resources); every rate here describes the entry point only
> WARNING: atom extraction read the whole input, and the atom cap probes 25 of the input's 127 atoms, spread over all of it (a stride of 5.08 atoms in document order): rates are estimated from that sample; pass --all-atoms to probe every atom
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
