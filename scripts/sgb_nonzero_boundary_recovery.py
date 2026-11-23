"""Explicitly route the retained recovery engine to nonzero-boundary fits."""
import argparse
import json
from pathlib import Path

import sgb_nonpolynomial_recovery as engine
import sgb_nonzero_boundary_qr as qr

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-nonzero-boundary-recovery-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    engine.qr = qr
    engine.OUT = OUT
    engine.main()
    report_path = OUT/'report.json'
    report = json.loads(report_path.read_text())
    assert report['passed'] and report['total_parameters'] == 19360
    assert 'data/derived/sgb-nonzero-boundary-qr-v1/comparison.json' in report['hashes']
    assert 'data/derived/sgb-nonpolynomial-qr-v1/comparison.json' not in report['hashes']
    receipt = dict(passed=True, report_sha256=qr.digest(report_path),
                   hashes={str(path.relative_to(ROOT)): qr.digest(path)
                           for path in (Path(__file__), Path(engine.__file__), Path(qr.__file__))},
                   scope='Explicit QR-module and output routing into unchanged recovery engine; verified actual input comparison path is nonzero-boundary dataset. No new solve or physical qualification.')
    path = OUT/'routing.json'
    if args.verify:
        assert json.loads(path.read_text()) == receipt
    else:
        with path.open('x') as stream:
            stream.write(json.dumps(receipt, indent=2)+'\n')
    print('Nonzero-boundary recovery routing verified', flush=True)


if __name__ == '__main__':
    main()
