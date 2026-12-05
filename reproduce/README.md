# Repeat it yourself

Every number in this repository can be rerun. [pins.json](pins.json) records the exact commit of Dokimi and of every repository that was checked, so a rerun sees the same files we saw.

## 1. Vendor skill scans (free, about 10 minutes)

The scans use only free checks, so no AI model is called and no account or key is needed.

**You need:** Linux (tested) or macOS (untested), `git`, and Python 3.11 or newer.

```bash
git clone https://github.com/vchamarthi/dokimi-evidence
```

```bash
cd dokimi-evidence && ./reproduce/vendor-scan.sh
```

The script does three things:

1. Installs Dokimi at the commit the scan used, with locked dependencies, into its own folder.
2. Fetches each of the 14 vendor repositories at its pinned commit.
3. Runs the six free checks: `repo scan`, `repo inspect`, `repo budget`, `catalog formats`, `catalog check` and `catalog eval --tier static`.

To scan just one repository, name it:

```bash
./reproduce/vendor-scan.sh supabase/agent-skills
```

**Compare:** the results land in `dokimi-rerun/results/<owner>__<repo>/`. Each file there should match the file of the same name in [studies/01-vendor-skill-scans/proof/](../studies/01-vendor-skill-scans/proof/), apart from run IDs, timings and folder paths.

**Tested:** this script was run on a fresh Linux machine (GitHub Actions) for Supabase and Vercel. The skill-check findings matched the published proof: the same 2 and the same 28 finding codes. The other five checks were not compared.

**What a rerun can't reproduce:** the real / false alarm / unclear verdicts. A person made those by reading the source. The reasons are recorded in each vendor's verdict file, and [how we judged](../docs/how-we-judged.md) explains the rules.

## 2. External repos (free checks free; measurements paid)

There are two kinds of run here.

| Kind | Cost | What you need |
|---|---|---|
| Free checks (`repo scan`, `repo inspect`, `repo budget`, `catalog check`) | $0 | git, Python 3.11+ |
| Measurements (reach, routing, docs-as-context) | A few dollars per repository | Claude Code signed in, or an API key |

**Install Dokimi at the commit this study used** (these install steps weren't rerun for this page; the lock file was confirmed to exist at that commit):

```bash
python3 -m venv .venv && . .venv/bin/activate
```

```bash
pip install --no-deps --require-hashes -r https://raw.githubusercontent.com/intel/dokimi/f310d2873afa004d9e5ffc621fffc540a016f117/dokimi/requirements.lock.txt
```

```bash
pip install --no-deps "dokimi @ git+https://github.com/intel/dokimi@f310d2873afa004d9e5ffc621fffc540a016f117#subdirectory=dokimi"
```

**Fetch a repository at its pinned commit.** The commits are in `pins.json` under `external_repos`. For example, oneTBB:

```bash
git init oneTBB && cd oneTBB && git fetch --depth 1 https://github.com/uxlfoundation/oneTBB 136e293ea9113ce7e2dcd41fa6f8aacca8835865 && git checkout FETCH_HEAD && cd ..
```

**Run the free checks:**

```bash
dokimi repo scan oneTBB && dokimi repo budget oneTBB
```

**Rerun a measurement.** Every run folder in [studies/02-external-repos/proof/](../studies/02-external-repos/proof/) has a `meta.json`:

- `command` is the exact command, in order.
- `repo_sha` is the commit it ran against.
- `versions` lists the Dokimi and assistant versions.
- `expected_model_calls` is how many paid calls it made.

In those commands, the placeholders `<lab>` and `<checkouts>` stand for your working folder and the folder holding the fetched repositories. `_tools/dok` is a thin wrapper that runs `dokimi`.

AI answers vary from run to run. Expect your measurements to be close to ours, not identical. That's why the study repeats runs and reports how often a result held, rather than relying on a single answer.

## 3. The CI template

The [free scan template](../add-to-ci/) was run on GitHub Actions against a sample skill folder:

- green with a clean skill;
- red with a broken skill;
- green, with warnings listed, for a skill that loads but has problems.

The outputs are quoted on that page.
