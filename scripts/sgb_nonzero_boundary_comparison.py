"""Route retained exact-decimal comparisons to the nonzero-boundary field results."""
import argparse
import json
from pathlib import Path
from types import SimpleNamespace

import sgb_nonpolynomial_comparison as engine
import sgb_nonzero_boundary_diagnostics as diagnostic

ROOT = diagnostic.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-comparison-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    source = diagnostic.OUT/'field'
    engine.diagnostic = SimpleNamespace(OUT=source, digest=diagnostic.digest, LABELS=diagnostic.engine.LABELS)
    engine.OUT = OUT
    engine.main()
    report_path = OUT/'report.json'
    report = json.loads(report_path.read_text())
    assert str((source/'report.json').relative_to(ROOT)) in report['hashes']
    receipt = dict(passed=True, report_sha256=diagnostic.digest(report_path),
                   hashes={str(path.relative_to(ROOT)): diagnostic.digest(path)
                           for path in (Path(__file__), Path(engine.__file__), source/'report.json')},
                   scope='Explicit new-dataset routing into unchanged descriptive comparison engine; all arms/repeats/points retained. No new fit or acceptance threshold.')
    path = OUT/'routing.json'
    if args.verify:
        assert json.loads(path.read_text()) == receipt
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(receipt, indent=2)+'\n')


if __name__ == '__main__':
    main()
