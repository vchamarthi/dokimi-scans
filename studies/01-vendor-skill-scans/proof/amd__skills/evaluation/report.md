# Catalog static evaluation

Static checks: **fail**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 29 of 29 rows (29 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| apu-memory-tuner | True | pass | no_tasks | 0 |
| eaiapps-guided-install | True | pass | no_tasks | 0 |
| eval-post-processing | True | fail | no_tasks | 0 |
| flydsl-kernel-authoring | True | pass | no_tasks | 0 |
| flydsl-kernel-trace-analysis | True | pass | no_tasks | 0 |
| hyperloom-workload-optimizer | True | pass | no_tasks | 0 |
| lemonade-router-builder | True | pass | no_tasks | 0 |
| local-ai-app-integration | True | pass | no_tasks | 0 |
| local-ai-use | True | pass | no_tasks | 0 |
| magpie-kernel-evaluator | True | pass | no_tasks | 0 |
| moat-cuda-to-rocm | True | pass | no_tasks | 0 |
| quality-llm-eval | True | fail | no_tasks | 0 |
| quark-install | True | pass | no_tasks | 0 |
| quark-torch-llm-ptq | True | pass | no_tasks | 0 |
| rocm-doctor | True | pass | no_tasks | 0 |
| rocprof-compute-kernel-bottleneck | True | pass | no_tasks | 0 |
| rocprof-compute-memory | True | pass | no_tasks | 0 |
| rocprof-compute-pc-sampling | True | pass | no_tasks | 0 |
| rocprof-compute-roofline | True | pass | no_tasks | 0 |
| rocprof-compute-speed-of-light | True | pass | no_tasks | 0 |
| rocprof-compute-torch-trace | True | pass | no_tasks | 0 |
| rocprofiler-pc-sampling | True | pass | no_tasks | 0 |
| rocprofiler-systems-choosing-a-profiling-preset | True | pass | no_tasks | 0 |
| rocprofiler-systems-discovering-profiling-options | True | pass | no_tasks | 0 |
| rocprofiler-systems-instrumenting-binaries | True | pass | no_tasks | 0 |
| serving-llms-on-epyc | True | pass | no_tasks | 0 |
| serving-llms-on-instinct | True | pass | no_tasks | 0 |
| tracelens-analysis-orchestrator | True | pass | no_tasks | 0 |
| workflow-llm-eval | True | fail | no_tasks | 0 |

- apu-memory-tuner: bundle-file-unreferenced: 1 of 5 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- apu-memory-tuner: script-lint: bundled-script lint: ruff 3 (S603 x3)

- eaiapps-guided-install: allowed-tools-unrestricted-bash: allowed-tools grants Bash for every command (no pattern, or Bash(*)); scope it, e.g. Bash(git:*) Bash(python3 scripts/*)

- eaiapps-guided-install: bundle-file-unreferenced: 1 of 6 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- eaiapps-guided-install: script-lint: bundled-script lint: ruff 19 (S101 x18, S603 x1)

- eval-post-processing: skill-load: Skill 'eval-post-processing' (/tmp/task5/amd__skills/skills/tracelens-analysis-orchestrator/evals/skills/eval-post-processing/SKILL.md) has no frontmatter: the file does not start with a '---' line, so it has no name or description. Add a YAML block between two '---' lines.

- flydsl-kernel-authoring: allowed-tools-unrestricted-bash: allowed-tools grants Bash for every command (no pattern, or Bash(*)); scope it, e.g. Bash(git:*) Bash(python3 scripts/*)

- flydsl-kernel-authoring: body-too-large: SKILL.md body is 498 lines and about 5210 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- flydsl-kernel-authoring: bundle-file-unreferenced: 1 of 6 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- flydsl-kernel-trace-analysis: allowed-tools-unrestricted-bash: allowed-tools grants Bash for every command (no pattern, or Bash(*)); scope it, e.g. Bash(git:*) Bash(python3 scripts/*)

- flydsl-kernel-trace-analysis: bundle-file-unreferenced: 1 of 3 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- flydsl-kernel-trace-analysis: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- flydsl-kernel-trace-analysis: script-lint: bundled-script lint: ruff 4 (F821 x4)

- hyperloom-workload-optimizer: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- hyperloom-workload-optimizer: install-unpinned: 1 install name no version (pip hyperloom-inference-optimizer); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- lemonade-router-builder: body-too-large: SKILL.md body is 407 lines and about 5747 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- lemonade-router-builder: bundle-file-unreferenced: 1 of 5 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- lemonade-router-builder: script-lint: bundled-script lint: ruff 1 (S603 x1)

- local-ai-app-integration: body-too-large: SKILL.md body is 459 lines and about 5877 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- local-ai-app-integration: bundle-file-unreferenced: 1 of 2 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- local-ai-use: bundle-file-unreferenced: 1 of 4 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- local-ai-use: script-lint: bundled-script lint: ruff 3 (S310 x1, S603 x1, S604 x1)

- magpie-kernel-evaluator: bundle-file-unreferenced: 1 of 3 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- moat-cuda-to-rocm: body-too-large: SKILL.md body is 393 lines and about 6231 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- moat-cuda-to-rocm: bundle-file-unreferenced: 1 of 20 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- moat-cuda-to-rocm: install-unpinned: 1 install name no version (pip cmake); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- moat-cuda-to-rocm: script-lint: bundled-script lint: ruff 1 (S603 x1)

- quality-llm-eval: skill-load: Skill 'quality-llm-eval' (/tmp/task5/amd__skills/skills/tracelens-analysis-orchestrator/evals/skills/quality-llm-eval/SKILL.md) has no frontmatter: the file does not start with a '---' line, so it has no name or description. Add a YAML block between two '---' lines.

- quark-install: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- quark-install: install-unpinned: 1 install name no version (pip amd-quark); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- quark-torch-llm-ptq: bundle-file-unreferenced: 2 of 6 bundled scripts and documents are never named in SKILL.md or a document it names (references/example-fp8-qwen3-8b.md, skill-card.md); no document names them. Name each one where it is used, or remove it

- rocm-doctor: bundle-file-unreferenced: 1 of 2 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocm-doctor: install-unpinned: 3 installs name no version (pip torch, pip torchvision, pip torchaudio); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- rocm-doctor: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 93); save the file, read it, then run it

- rocm-doctor: script-lint: bundled-script lint: ruff 3 (S603 x2, S101 x1)

- rocprof-compute-kernel-bottleneck: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprof-compute-memory: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprof-compute-pc-sampling: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprof-compute-roofline: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprof-compute-speed-of-light: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprof-compute-torch-trace: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprofiler-pc-sampling: bundle-file-unreferenced: 1 of 3 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprofiler-pc-sampling: script-lint: bundled-script lint: ruff 5 (S108 x4, S101 x1)

- rocprofiler-systems-choosing-a-profiling-preset: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprofiler-systems-discovering-profiling-options: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- rocprofiler-systems-instrumenting-binaries: bundle-file-unreferenced: 1 of 1 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- serving-llms-on-epyc: allowed-tools-unrestricted-bash: allowed-tools grants Bash for every command (no pattern, or Bash(*)); scope it, e.g. Bash(git:*) Bash(python3 scripts/*)

- serving-llms-on-epyc: body-too-large: SKILL.md body is 407 lines and about 5499 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- serving-llms-on-epyc: bundle-file-unreferenced: 1 of 7 bundled scripts and documents are never named in SKILL.md or a document it names (skill-card.md); no document names them. Name each one where it is used, or remove it

- serving-llms-on-epyc: script-lint: bundled-script lint: ruff 10 (S310 x4, S602 x3, S603 x2)

- serving-llms-on-instinct: allowed-tools-unrestricted-bash: allowed-tools grants Bash for every command (no pattern, or Bash(*)); scope it, e.g. Bash(git:*) Bash(python3 scripts/*)

- serving-llms-on-instinct: bundle-file-unreferenced: 3 of 7 bundled scripts and documents are never named in SKILL.md or a document it names (scripts/detect.py, scripts/sync_recipes.py, skill-card.md); no document names them. Name each one where it is used, or remove it

- serving-llms-on-instinct: script-lint: bundled-script lint: ruff 13 (S603 x7, S602 x2, S310 x2)

- tracelens-analysis-orchestrator: bundle-file-unreferenced: 9 of 22 bundled scripts and documents are never named in SKILL.md or a document it names (agents/convolution-analyzer.md, agents/elementwise-analyzer.md, agents/gemm-analyzer.md, ...); no document names them. Name each one where it is used, or remove it

- tracelens-analysis-orchestrator: install-unpinned: 1 install name no version (pip pip); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- tracelens-analysis-orchestrator: pipe-to-shell: a download is piped into a shell or interpreter in evals/README.md (line 50); save the file, read it, then run it

- tracelens-analysis-orchestrator: pipe-to-shell: a download is piped into a shell or interpreter in evals/eval_scripts/run_pi_analysis_in_docker.sh (line 511, 514, 517); save the file, read it, then run it

- tracelens-analysis-orchestrator: script-lint: bundled-script lint: ruff 2 (S101 x2)

- workflow-llm-eval: skill-load: Skill 'workflow-llm-eval' (/tmp/task5/amd__skills/skills/tracelens-analysis-orchestrator/evals/skills/workflow-llm-eval/SKILL.md) has no frontmatter: the file does not start with a '---' line, so it has no name or description. Add a YAML block between two '---' lines.
