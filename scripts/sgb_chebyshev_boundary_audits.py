"""Run unchanged horizon/ingoing audits on the controlled boundary variant."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from unittest.mock import patch

import sgb_horizon_constraint_precision as horizon
import sgb_ingoing_residual_audit as ingoing

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-chebyshev-boundary-fit-v1/report.json'
OUT = ROOT/'data/derived/sgb-chebyshev-boundary-audits-v1/manifest.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    paths = [Path(__file__),INPUT]
    for name,module in (('horizon',horizon),('ingoing',ingoing)):
        target = ROOT/f'data/derived/sgb-chebyshev-{name}-audit-v1/report.json'
        argv = [module.__file__]+(['--verify'] if args.verify else [])
        # Only input/output paths and CLI arguments change; audit math is reused verbatim.
        with patch.object(module,'INPUT',INPUT),patch.object(module,'OUT',target),patch.object(sys,'argv',argv):
            module.main()
        paths.extend((Path(module.__file__),target))
    manifest = dict(scope='Unchanged mathematical audits rerouted to new fit and distinct outputs.',
                    hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        assert json.loads(OUT.read_text())==manifest
        print('Both audit replays and manifest passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(manifest,indent=2)+'\n')


if __name__=='__main__':
    main()
