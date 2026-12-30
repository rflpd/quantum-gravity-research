"""Run the existing declaration audit inside a trusted pinned Mathlib checkout."""
from pathlib import Path
import os
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
REVIEW = ROOT / 'docs/skills/lean-proof-review/scripts/replay.py'
TOOLS = ROOT / '.local/einstein/tools'
VERSION = '4.37.1'
REV = '58f6e1abecd1dd1ec62c854c5c1d0aa266502bcf'


def replay(source, names):
    checkout = Path(os.environ.get('EINSTEIN_MATHLIB', TOOLS / f'mathlib4-{VERSION}')).resolve()
    source = Path(source).resolve(strict=True)
    pin = (source.parent / 'lean-toolchain').read_text().strip()
    if pin != f'leanprover/lean4:v{VERSION}':
        raise ValueError('source toolchain differs from pinned Mathlib release')
    if not (checkout / '.git').exists():
        raise ValueError(f'expected a trusted Mathlib checkout at {checkout}')
    rev = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=checkout, text=True).strip()
    if rev != REV or (checkout / 'lean-toolchain').read_text().strip() != pin:
        raise ValueError('wrong Mathlib revision or toolchain')
    if subprocess.check_output(['git', 'status', '--porcelain'], cwd=checkout):
        raise ValueError('review changes in Mathlib before replay')
    bindir = TOOLS / f'lean-{VERSION}-linux/bin'
    env = os.environ.copy()
    env.pop('LEAN_PATH', None)
    if (bindir / 'lake').is_file():
        env['PATH'] = str(bindir) + os.pathsep + env['PATH']
    lake = shutil.which('lake', path=env['PATH'])
    if not lake:
        raise ValueError('matching Lake installation required')
    print('Mathlib', rev, flush=True)
    return subprocess.run([lake, 'env', sys.executable, str(REVIEW), str(source), *names],
                          cwd=checkout, env=env, timeout=240).returncode


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit('usage: replay.py file.lean declaration [declaration ...]')
    try:
        sys.exit(replay(sys.argv[1], sys.argv[2:]))
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        sys.exit(str(error))
