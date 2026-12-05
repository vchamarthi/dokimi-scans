# amd/skills

Public main was cloned shallowly and detached at [755d85d0b78906fbf741f6a0c29fa2ae752517e5](https://github.com/amd/skills/tree/755d85d0b78906fbf741f6a0c29fa2ae752517e5). The checkout was clean. Git ls-remote confirmed the same tip after checkout. Push is disabled locally.

## Package scope

The repository tracks 29 SKILL.md files. Of these, 25 are direct children of skills/, three live inside the TraceLens evaluation harness (evals/skills/), and one is in staging/. The Claude marketplace manifest registers five paths. README.md documents catalog federation and notes that files larger than 100 KB can be kept upstream.

## Findings

The whole-repository check produced 26 warning rows and three load errors. All three errors concern private-to-the-bundle TraceLens evaluation helpers. Their YAML name and description follow a six-line license preamble. That placement breaks a strict frontmatter reader; it does not mean three of AMD's 25 direct skills failed. Two installer instructions in the TraceLens evaluation harness and one in the published ROCm doctor pipe downloads directly to a shell. [Evaluation helper](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/tracelens-analysis-orchestrator/evals/skills/quality-llm-eval/SKILL.md#L7) · [ROCm install](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/rocm-doctor/SKILL.md#L93)

A genuine missing pointer is the Quark worked example for Qwen3-8B. The packaged reference walks through the same model family the main skill names. The warning also names AMD's required governance card. These two files merit different advice. [Worked example](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/quark-torch-llm-ptq/references/example-fp8-qwen3-8b.md)

## Dokimi backlog

- Root skill-card.md is required, human-facing documentation. The old recommendation to remove it appeared across the catalog. [Governance card requirement](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/README.md#L128)
- A skill can locate helpers through its entry script or point to a family of agent templates with a glob. The baseline advises removing detect.py even though plan.py invokes it, and reports analyzer guides unreferenced despite the explicit agents/*.md pointer. Follow bounded local script references and match explicit file globs relative to the deployment layout. [Script invocation](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/serving-llms-on-instinct/scripts/plan.py#L207) · [Agent family](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/tracelens-analysis-orchestrator/SKILL.md#L57)
- Four undefined names are intentional in a non-executable trace source-map fixture. The ROCm “unpinned packages” come exclusively from three stored mock CLI replies under evals/fixtures/. Separate fixture diagnostics from executable instructions and keep actual eval scripts visible. [Trace fixture](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/flydsl-kernel-trace-analysis/evals/fixtures/offline/ui_output_agent_0_dispatch_3/source_0_kernel.py#L1)
- Repository inspection overlooked CI's explicit unittest invocation. The trace-analysis description expresses its actual task using an imperative rather than one of Dokimi's recognized cues. Improve test-runner discovery and report language heuristics as such. [CI test](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/.github/workflows/validate.yml#L52) · [Trace-analysis description](https://github.com/amd/skills/blob/755d85d0b78906fbf741f6a0c29fa2ae752517e5/skills/flydsl-kernel-trace-analysis/SKILL.md#L3)

## Reading the receipts

The static eval subjects and inventory repeat the catalog-check findings. The three skill-load errors and matching catalog-formats messages describe the same placement problem. Granularity proposed 15 merges and one split, with no user-session evidence. The default budget finds no startup guidance. No tasks ran.

The ledger records 11 confirmed, 29 false, 2 unclear and 49 informational observations. The five unrestricted Bash declarations are permission inventory. The source did not establish a narrower required scope.
