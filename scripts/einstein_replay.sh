#!/usr/bin/env bash
# Run on a clean export, under the controller's active AGENTS.md quota watch.
set -euo pipefail
cd "$(dirname "$0")/.."
unset PYTHONPATH PYTHONHOME
export PYTHONNOUSERSITE=1 PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1
scratch=$(mktemp -d)
trap 'rm -rf -- "$scratch"' EXIT
python -c 'import sys,flint,mpmath; print(sys.version, flint.__version__, mpmath.__version__)'
python -m unittest tests/test_einstein_{scalar_reference,census,graft,rank,two,window}.py
python scripts/einstein_scalar_compare.py
review="$PWD/scripts/review/e91"
cd "$scratch"
python "$review/referee.py" > corrected.log
python "$review/cross.py" > cross.log
grep -Fx 'inside first enclosure' cross.log
python - "$review/verdict.txt" <<'PY'
import sys
from pathlib import Path
from flint import arb, ctx
ctx.dps = 410
def ball(file, prefix):
    return arb(next(line.removeprefix(prefix) for line in Path(file).read_text().splitlines()
                    if line.startswith(prefix)))
frozen = ball(sys.argv[1], 'certified ')
for file, prefix in [('corrected.log', 'certified '), ('cross.log', 'check with tails ')]:
    fresh = ball(file, prefix)
    if not frozen.overlaps(fresh) or not fresh.rad() < arb('1e-21'):
        raise ArithmeticError(file)
print('Both independent replays agree with the frozen E91 interval')
PY
