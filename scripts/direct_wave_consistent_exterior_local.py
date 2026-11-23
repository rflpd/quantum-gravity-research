"""Reassemble unchanged-coordinate local source using the corrected trajectory."""
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.special import betainc

from direct_wave_isem_grid_compare_v2 import verify


def main():
    grid = Path('data/derived/direct-wave-consistent-dense-track-v1')
    oldgrid = Path('data/derived/direct-wave-interval-refined-input-v1')
    old = Path('data/derived/direct-wave-interval-refined-local-v1')
    assert verify(grid/'report.json')['gate_pass']
    assert verify(oldgrid/'report.json')['gate_pass']
    assert verify(old/'report.json')['status']=='complete'
    nodes,prior = np.load(grid/'exterior.npz'),np.load(oldgrid/'nodes.npz')
    assert np.array_equal(nodes['radii'].astype(float),prior['radii'])
    assert np.array_equal(nodes['weights'],prior['weights'])
    assert np.array_equal(nodes['orders'],prior['orders'])
    out = Path('data/derived/direct-wave-consistent-exterior-local-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),Path('scripts/direct_wave_isem_grid_compare_v2.py'),
             grid/'report.json',grid/'exterior.npz',oldgrid/'report.json',oldgrid/'nodes.npz',old/'report.json']
    rows = []
    for omega in (.5,-.5):
        oldpath = old/f'{omega}.npz'
        paths.append(oldpath)
        source = np.load(oldpath)
        normpath = Path('data/derived/direct-wave-consistent-startup-local-v1')/f'{omega}.npz'
        normreport = normpath.parent/'report.json'
        assert verify(normreport)['status']=='complete'
        assert complex(source['wronskian'])==complex(np.load(normpath)['wronskian'])
        paths.extend([normpath,normreport])
        window = betainc(4,4,np.clip(nodes['states'][0]/60,0,1))
        integrand = source['source']*nodes['jacobian']*window*np.exp(1j*(omega*nodes['states'][0]-2*nodes['states'][1]))/source['wronskian']
        vals = [complex(np.sum(nodes['weights'][nodes['orders']==o]*integrand[nodes['orders']==o])) for o in (32,64)]
        arr = out/f'{omega}.npz'
        np.savez(arr,radial=source['radial'],derivative=source['derivative'],source=source['source'],
                 wronskian=source['wronskian'],window=window,integrand=integrand)
        paths.append(arr)
        rows.append(dict(omega=omega,integrals=[[z.real,z.imag] for z in vals]))
    report = dict(status='complete',rows=rows,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Local source/radial reuse at exactly equal fixed radii and unchanged physical parameters; corrected consistent trajectory/Jacobian/window. Local normalization identical to corrected startup. Separate independent comparison required.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()
