"""Reroute unchanged infinity audit to the coefficient-constraint refit."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import sgb_asymptotic_constraint_audit as audit

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-asymptotic-coefficient-fit-v1/degree-30.json'
OUT = ROOT/'data/derived/sgb-asymptotic-coefficient-audit-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    argv = [audit.__file__]+(['--verify'] if args.verify else [])
    with patch.object(audit,'INPUTS',[INPUT]),patch.object(audit,'OUT',OUT),patch.object(sys,'argv',argv):
        audit.main()
    paths = [Path(__file__),Path(audit.__file__),INPUT,OUT]
    report = dict(scope='Unchanged audit mathematics; original_node_max refers to former sampling nodes.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    manifest = OUT.parent/'manifest.json'
    if args.verify:
        assert json.loads(manifest.read_text())==report
        print('Coefficient constraint audit manifest passed')
    else:
        manifest.write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
