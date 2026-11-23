"""Common coverage/source checks and fresh degree26 reference expansions."""
import hashlib
import json
from pathlib import Path
import numpy as np
import sgb_split_radial_inputs as preparation

ROOT = preparation.ROOT
OUT = preparation.OUT


def main():
    paths = [Path(__file__),Path(preparation.__file__)]
    reference = ROOT/'data/derived/sgb-factored-fit-v1/added.npz'
    ref = np.load(reference)
    paths.append(reference)
    rows = []
    for n in (22,30):
        report_path = OUT/f'degree-{n}/report.json'
        report = json.loads(report_path.read_text())
        for relative,digest in report['hashes'].items():
            assert hashlib.sha256((ROOT/relative).read_bytes()).hexdigest()==digest
        added = OUT/f'degree-{n}/added.npz'
        data = np.load(added)
        assert np.array_equal(data['points'],ref['points'])
        assert np.array_equal(data['targets'],ref['targets'])
        assert np.isfinite(data['expanded']).all()
        assert report['map_gate']['rounded']['passed']
        rows.append(dict(n=n,points_exact=True,targets_exact=True,expanded_shape=list(data['expanded'].shape)))
        paths.extend((report_path,added))
    preparation.initialize(26)
    spots = (0,107,108,260)
    for i in spots:
        matrix,target = preparation.expand(i)
        assert np.array_equal(matrix,ref['expanded'][i])
        assert np.array_equal(target,ref['targets'][i])
    report = dict(rows=rows,degree26_reference_spots_exact=list(spots),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Common261point coverage/source arrays and degree26 expansion policy confirmed. No new degree22/30 design or fit; convergence untested.')
    target = OUT/'common-check.json'
    if target.exists():
        assert json.loads(target.read_text())==report
    else:
        target.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
