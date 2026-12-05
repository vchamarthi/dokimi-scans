set -euo pipefail
minor=$1
uv --version
uv venv --seed --python "$minor" /tmp/verified-py
export PATH="/tmp/verified-py/bin:$PATH"
export VIRTUAL_ENV=/tmp/verified-py
uv pip install --no-deps --require-hashes -r requirements.lock.txt -r requirements-ci.lock.txt
test -L ../.venv
ln -sfn /tmp/verified-py ../.venv
python -VV
python -m pytest -n 4 --outcomes --outcomes-report=/tmp/evidence/outcomes.json --journeys-report=/tmp/evidence/journeys.json --junitxml=/tmp/evidence/tests.xml -q --tb=short
