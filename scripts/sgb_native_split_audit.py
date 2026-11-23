"""Compile strict arithmetic kernel and compare with established Python outputs."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time
from unittest.mock import patch
import numpy as np
import sgb_split_design as prior
import sgb_native_split as native
from sgb_split_product import split

ROOT = prior.ROOT
OUT = native.LIBRARY.parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    command = ['gcc','-O2','-std=c11','-fPIC','-shared','-fno-fast-math','-ffp-contract=off',str(ROOT/'scripts/sgb_native_split.c'),'-o',str(native.LIBRARY)]
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
        subprocess.run(command,check=True)
    started = time.perf_counter()
    with patch.object(prior,'rows_product',native.rows_product):
        count = prior.kernel_check()
    elapsed = time.perf_counter()-started
    rng = np.random.default_rng(17026)
    checks = []
    for shape in ((3,7,5),(8,32,19),(2,129,31)):
        rows,inner,columns = shape
        left = rng.normal(size=(rows,inner))
        right = rng.normal(size=(inner,columns))
        parts = split(right)
        expected = prior.rows_product(left,parts)
        actual = native.rows_product(left,parts)
        assert np.array_equal(actual,expected)
        checks.append(list(shape))
    paths = [Path(__file__),native.LIBRARY,ROOT/'scripts/sgb_native_split.c',Path(native.__file__),Path(prior.__file__),ROOT/'scripts/sgb_split_product.py',ROOT/'data/derived/sgb-split-product-audit-v1/products.npz']
    report = dict(audited_rows_exact=count,random_shapes_exact=checks,compile_command=command,
                  compiler=subprocess.run(['gcc','--version'],capture_output=True,text=True,check=True).stdout.splitlines()[0],
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Same partial products and compensation order, no fast-math or fused contraction. Sixteen MP-audited row arrays and three deterministic shape controls, not full-design equivalence.')
    if args.verify:
        assert json.loads((OUT/'report.json').read_text())==report
        print('Native split audit replay passed')
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(audited_rows_exact=count,random_shapes_exact=checks,kernel_check_seconds=elapsed),indent=2))


if __name__=='__main__':
    main()
