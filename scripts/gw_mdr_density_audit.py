"""Inspect only frozen alpha=0 density grids; no inference or sample selection."""
import argparse
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import zipfile

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT/'data/raw/gw-mdr-v1'
OUT = ROOT/'data/derived/gw-mdr-v1/density_audit.json'


def audit():
    receipt = json.loads((RAW/'receipt.json').read_text())
    data = (RAW/'pdf.zip').read_bytes()
    assert len(data)==94846535
    assert hashlib.md5(data).hexdigest()=='8b61906fedd08ac0311fe686d8f6e857'
    assert hashlib.sha256(data).hexdigest()==receipt['sha256']
    with zipfile.ZipFile(io.BytesIO(data)) as archive:
        selected = sorted(i for i in archive.namelist() if i.endswith('_alpha_0p0_pdf.dat'))
        assert len(selected)==43
        events = [PurePosixPath(i).parts[1] for i in selected]
        assert len(set(events))==43
        split = {'O1O2':[e for e in events if e.startswith(('GW15','GW17'))],
                 'O3':[e for e in events if e.startswith(('GW19','GW20'))]}
        assert len(split['O1O2'])==8 and len(split['O3'])==35
        rows = []
        for name,event in zip(selected,events):
            info = archive.getinfo(name)
            assert info.file_size < 2*1024**2
            raw = archive.read(name)
            grid = np.loadtxt(io.BytesIO(raw))
            assert grid.ndim==2 and grid.shape[0]==2
            x,p = grid
            assert np.isfinite(grid).all() and np.all(np.diff(x)>0)
            assert np.all(p>=0) and p.max()>0
            assert x[0]<0<x[-1]
            norm = float(np.trapezoid(p,x))
            assert norm>0
            rows.append(dict(event=event, member=name, sha256=hashlib.sha256(raw).hexdigest(),
                             points=len(x), integral=norm,
                             x_min=float(x[0]),x_max=float(x[-1]),
                             endpoints_relative_to_peak=[float(p[0]/p.max()),float(p[-1]/p.max())]))
    return dict(source_sha256=receipt['sha256'], chronological_split=split,
                alpha=0, rows=rows,
                max_integral_deviation_from_one=max(abs(r['integral']-1) for r in rows),
                status='GRID_AUDIT_ONLY; prior/support certification and baseline pending')


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    args=parser.parse_args()
    result=audit()
    if args.check:
        assert json.loads(OUT.read_text())==result
        print('Exact offline density audit replay PASS')
    else:
        OUT.write_text(json.dumps(result,indent=2)+'\n')
        print('Events:',len(result['rows']), 'Max normalization deviation:',
              result['max_integral_deviation_from_one'])
        print('Largest endpoint/peak:',max(max(r['endpoints_relative_to_peak']) for r in result['rows']))


if __name__=='__main__':
    main()
