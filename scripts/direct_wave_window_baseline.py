"""Complete baseline refinement without adding its existing ramp boundary twice."""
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
    out = Path('data/derived/direct-wave-window-baseline-v1')
    out.mkdir(exist_ok=False)
    inp = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    ang = Path('data/derived/direct-wave-frequency-extension-v1/angular_-1.0.json')
    c = json.loads(inp.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    end = brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track = QuadratureTrack(c,end,.005,32)
    with patch.object(integral,'angular_for',lambda w:json.loads(ang.read_text())['values']):
        row,arrays = integral.calculate(-1.,-75,.01,12,256,track,c)
    path = out/'arrays.npz'
    np.savez(path,**arrays)
    row.update(arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in
                [Path(__file__),inp,ang,Path('scripts/direct_wave_regular_integral.py')]})
    (out/'report.json').write_text(json.dumps(row,indent=2)+'\n')
    print(json.dumps(row),flush=True)


if __name__=='__main__':
    main()
