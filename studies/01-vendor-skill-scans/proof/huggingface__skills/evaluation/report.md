# Catalog static evaluation

Static checks: **pass**

No model, Docker, skill script, oracle or task verifier was run. This result does not validate skill utility or hardware performance.

Selected skills: 19 of 19 rows (19 distinct names).
Selection is by skill name. Every SKILL.md the catalog lists is a row, nested and load-error rows included; 0 row(s) share a name with an earlier row and are selected with it, as the duplicate check reports.
Excluded rows: 0 (a full run selects every row).

| Skill | Selected | Static checks | Runtime evaluation | Actual tasks |
|---|---|---|---|---|
| hf-cli | True | pass | no_tasks | 0 |
| hf-cloud-aws-context-discovery | True | pass | no_tasks | 0 |
| hf-cloud-python-env-setup | True | pass | no_tasks | 0 |
| hf-cloud-sagemaker-deployment-planner | True | pass | no_tasks | 0 |
| hf-cloud-sagemaker-iam-preflight | True | pass | no_tasks | 0 |
| hf-cloud-sagemaker-production-defaults | True | pass | no_tasks | 0 |
| hf-cloud-serving-image-selection | True | pass | no_tasks | 0 |
| hf-mem | True | pass | no_tasks | 0 |
| huggingface-datasets | True | pass | no_tasks | 0 |
| huggingface-gradio | True | pass | no_tasks | 0 |
| huggingface-lora-space-builder | True | pass | no_tasks | 0 |
| huggingface-papers | True | pass | no_tasks | 0 |
| huggingface-spaces | True | pass | no_tasks | 0 |
| huggingface-trackio | True | pass | no_tasks | 0 |
| huggingface-vision-trainer | True | pass | no_tasks | 0 |
| huggingface-zerogpu | True | pass | no_tasks | 0 |
| train-sentence-transformers | True | pass | no_tasks | 0 |
| transformers-js | True | pass | no_tasks | 0 |
| trl-training | True | pass | no_tasks | 0 |

- hf-cli: body-too-large: SKILL.md body is 238 lines and about 8197 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- hf-cli: pipe-to-shell: a download is piped into a shell or interpreter in SKILL.md (line 6); save the file, read it, then run it

- hf-cloud-python-env-setup: install-unpinned: 4 installs name no version (pip boto3, pip awscli, pip pip, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- hf-cloud-python-env-setup: script-lint: bundled-script lint: ruff 8 (S603 x7, S607 x1)

- hf-cloud-sagemaker-iam-preflight: script-lint: bundled-script lint: ruff 2 (S603 x2)

- hf-cloud-sagemaker-production-defaults: body-too-large: SKILL.md body is 414 lines and about 6674 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- hf-cloud-sagemaker-production-defaults: script-lint: bundled-script lint: ruff 3 (S603 x3)

- hf-cloud-serving-image-selection: script-lint: bundled-script lint: ruff 5 (S603 x5)

- huggingface-datasets: install-unpinned: 1 install name no version (npx @huggingface/hub); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- huggingface-gradio: install-unpinned: 1 install name no version (pip gradio); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- huggingface-lora-space-builder: body-too-large: SKILL.md body is 389 lines and about 8195 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- huggingface-spaces: install-unpinned: 3 installs name no version (pip huggingface_hub, pip custom_rasterizer-0.1-cp310-cp310-linux_x86_64.whl, pip git); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- huggingface-trackio: install-unpinned: 1 install name no version (pip trackio); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- huggingface-vision-trainer: body-too-large: SKILL.md body is 588 lines and about 7286 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- huggingface-vision-trainer: install-unpinned: 13 installs name no version (pip transformers, pip datasets, pip monai, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- huggingface-vision-trainer: script-lint: bundled-script lint: ruff 1 (S310 x1)

- train-sentence-transformers: install-unpinned: 6 installs name no version (pip trackio, pip duckdb, pip sentence-transformers, ...); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)

- train-sentence-transformers: pipe-to-shell: a download is piped into a shell or interpreter in references/hf_jobs_execution.md (line 9); save the file, read it, then run it

- train-sentence-transformers: script-lint: bundled-script lint: ruff 13 (S110 x13)

- transformers-js: body-too-large: SKILL.md body is 680 lines and about 5994 tokens (characters / 4); the limit is 500 lines or 5000 tokens. Move the detail into bundled files.

- transformers-js: description-no-when: description has no 'when' clause (e.g. 'use when ...'); the model chooses the skill from the description alone

- transformers-js: install-unpinned: 2 installs name no version (npm @huggingface/transformers, npm @huggingface/tokenizers); pin each as `pkg==1.2.3` (pip) or `pkg@1.2.3` (npm)
