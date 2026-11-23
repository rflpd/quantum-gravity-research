"""Common-grid early/late source partition; not an observer-time separation."""
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from scipy.optimize import brentq
from scipy.special import betainc

import direct_wave_regular_integral as integral
from direct_wave_generic_plunge import geometry
from direct_wave_quadrature_track import QuadratureTrack


def merged_breaks(values, tolerance=1e-12):
    result = []
    for value in sorted(values):
        if not result or value-result[-1] > tolerance:
            result.append(value)
    return result


def pair(value):
    return [float(value.real), float(value.imag)]


def main():
    out = Path('data/derived/direct-wave-startup-partition-v1')
    out.mkdir(exist_ok=False)
    inp = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(inp.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    end = brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track = QuadratureTrack(c,end,.005,32)
    boundaries = [brentq(lambda y:track.sol(y)[0]-t,0,end) for t in (30,60,90)]
    original_grid, original_window = integral.panel_grid, integral.window
    rows = []
    for omega in (-1.,.9):
        angular = json.loads(Path(f'data/derived/direct-wave-frequency-extension-v1/angular_{omega}.json').read_text())['values']
        for panels in (64,128):
            with patch.object(integral,'angular_for',lambda w:angular), \
                 patch.object(integral,'window',lambda t,s:original_window(t*2,s)), \
                 patch.object(integral,'panel_grid',lambda b,n,k:original_grid(merged_breaks([*b,*boundaries]),n,k)):
                _, arrays = integral.calculate(omega,-75,.01,12,panels,track,c)
            time = track.sol(arrays['y'])[0]
            early = time < 90
            base = betainc(4,4,np.clip(time/30,0,1))
            assert np.all(base>0)
            parts = []
            for duration in (30,60,90):
                ratio = betainc(4,4,np.clip(time/duration,0,1))/base
                assert np.all(ratio<=1+1e-14)
                values = arrays['weights']*arrays['integrand']*ratio
                start, late, total = np.sum(values[early]),np.sum(values[~early]),np.sum(values)
                parts.append(dict(duration=duration,early=pair(start),late=pair(late),total=pair(total),
                                  partition_error=float(abs(start+late-total)),
                                  cancellation_ratio=float((abs(start)+abs(late))/abs(total))))
            path = out/f'case_{omega}_{panels}.npz'
            np.savez(path,**arrays,time=time)
            row = dict(omega=omega,panels=panels,parts=parts,arrays=str(path),
                       arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest())
            rows.append(row)
            paths = [Path(__file__),inp,Path('scripts/direct_wave_regular_integral.py'),
                     Path('scripts/direct_wave_quadrature_track.py')]
            (out/'report.json').write_text(json.dumps(dict(rows=rows,complete=len(rows)==4,
                scope='Source coordinate-time partition only; equality after ramp is imposed by construction',
                hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}),indent=2)+'\n')
            print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
