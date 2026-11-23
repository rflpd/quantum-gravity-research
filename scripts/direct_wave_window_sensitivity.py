"""Startup-window sensitivity with unchanged orbit and late taper."""
import hashlib
import json
from pathlib import Path
from unittest.mock import patch

import numpy as np
from scipy.optimize import brentq

import direct_wave_regular_integral as integral
from direct_wave_generic_plunge import geometry
from direct_wave_quadrature_track import QuadratureTrack


def main():
    out = Path('data/derived/direct-wave-window-sensitivity-v1')
    out.mkdir(exist_ok=False)
    inputs = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(inputs.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    end = brentq(lambda y: geometry(y,c)[2]+80,0,20)
    track = QuadratureTrack(c,end,.005,32)
    original_window, original_grid = integral.window, integral.panel_grid
    rows = []
    cases = [(w,d,p) for w in (-1.,.9) for d in (30.,90.) for p in (64,128)]
    cases.append((-1.,60.,256))
    for omega,duration,panels in cases:
        angpath = Path(f'data/derived/direct-wave-frequency-extension-v1/angular_{omega}.json')
        angular = json.loads(angpath.read_text())['values']
        boundary = brentq(lambda y: track.sol(y)[0]-duration,0,end)

        def grid(breaks, count, order):
            return original_grid(sorted(set([*breaks,boundary])),count,order)

        with patch.object(integral,'angular_for',lambda w: angular), \
             patch.object(integral,'window',lambda t,s:original_window(t*60/duration,s)), \
             patch.object(integral,'panel_grid',grid):
            row,arrays = integral.calculate(omega,-75,.01,12,panels,track,c)
        target = out/f'case_{omega}_{int(duration)}_{panels}.npz'
        np.savez(target,**arrays)
        row.update(duration=duration,arrays=str(target),arrays_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
        rows.append(row)
        paths = [Path(__file__),inputs,Path('scripts/direct_wave_regular_integral.py'),
                 Path('scripts/direct_wave_quadrature_track.py'),
                 Path('scripts/direct_wave_source_integral_gate.py'),
                 Path('data/derived/direct-wave-frequency-extension-v1/report.json'),
                 *[Path(f'data/derived/direct-wave-frequency-extension-v1/angular_{w}.json') for w in (-1.,.9)]]
        report = dict(rows=rows,complete=len(rows)==len(cases),
            scope='Startup window sensitivity, not a waveform or physical modification',
            hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
