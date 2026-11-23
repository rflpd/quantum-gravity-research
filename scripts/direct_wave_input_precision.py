"""Rebuild plunge inputs at high precision and test their numerical impact."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


def build(digits):
    import mpmath as mp
    from direct_wave_generic_plunge import setup
    with mp.workdps(digits):
        a = mp.mpf(float(.7))
        z1 = 1+mp.root(1-a*a, 3)*(mp.root(1+a, 3)+mp.root(1-a, 3))
        z2 = mp.sqrt(3*a*a+z1*z1)
        ri = 3+z2-mp.sqrt((3-z1)*(3+z1+2*z2))
        den = ri**mp.mpf('.75')*mp.sqrt(ri**mp.mpf('1.5')-3*mp.sqrt(ri)+2*a)
        e = (ri**mp.mpf('1.5')-2*mp.sqrt(ri)+a)/den*mp.mpf(float(1+1e-5))
        l = (ri*ri-2*a*mp.sqrt(ri)+a*a)/den
        rp = 1+mp.sqrt(1-a*a)
        p = [e*e-1, mp.mpf(2), a*a*(e*e-1)-l*l, 2*(l-a*e)**2]
        rt = mp.findroot(lambda r: mp.polyval(p, r), (ri*mp.mpf('1.04'), ri*mp.mpf('1.06')))
        q = [p[0], p[1]+rt*p[0]]
        q.append(p[2]+rt*q[1])
        residual = p[3]+rt*q[2]
        assert abs(residual) < mp.mpf(10)**(-digits+10)
        values = dict(spin=a, ri=ri, energy=e, angular=l, rp=rp,
                      omega_h=a/(2*rp), kappa=mp.sqrt(1-a*a)/(2*rp), rt=rt, distance=rt-rp)
        return dict(constants={**{k: float(v) for k,v in values.items()}, 'quotient':[float(v) for v in q]},
                    decimal={**{k:mp.nstr(v,digits) for k,v in values.items()},
                             'quotient':[mp.nstr(v,digits) for v in q]}, residual=mp.nstr(residual,digits))


def worker(input_path, panels, output):
    from direct_wave_generic_plunge import geometry
    from direct_wave_quadrature_track import QuadratureTrack
    from direct_wave_regular_integral import calculate
    from scipy.optimize import brentq
    c = json.loads(input_path.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    end = brentq(lambda y: geometry(y,c)[2]+80, 0, 20)
    track = QuadratureTrack(c,end,.005,32)
    row, arrays = calculate(-.5,-75,.01,12,panels,track,c)
    np.savez(output.with_suffix('.npz'),**arrays)
    row['arrays_sha256'] = hashlib.sha256(output.with_suffix('.npz').read_bytes()).hexdigest()
    output.write_text(json.dumps(row,indent=2)+'\n')


def main():
    from direct_wave_generic_plunge import setup
    out = Path('data/derived/direct-wave-input-precision-v1')
    out.mkdir(exist_ok=False)
    low, high = build(60), build(90)
    assert low['constants'] == high['constants']
    old = setup(.7)
    old['quotient'] = old['quotient'].tolist()
    (out/'construction.json').write_text(json.dumps(dict(low=low,high=high,
        policy='Exact binary spin and energy multiplier held fixed; derived inputs rounded once'),indent=2)+'\n')
    rows = []
    for name,c in (('old',old),('rebuilt',high['constants'])):
        path = out/f'{name}.json'
        path.write_text(json.dumps(c,indent=2)+'\n')
        for panels in (128,256):
            target = out/f'{name}_{panels}.json'
            run = subprocess.run(['.tools/pybhpt/bin/python',__file__,'--input',str(path),
                '--panels',str(panels),'--output',str(target)],timeout=60,capture_output=True,text=True,
                env={**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'})
            row = dict(name=name,panels=panels,exit_code=run.returncode,stderr=run.stderr)
            if run.returncode == 0:
                row.update(json.loads(target.read_text()))
            rows.append(row)
            print(json.dumps(row),flush=True)
            report = dict(rows=rows,complete=len(rows)==4 and all(r['exit_code']==0 for r in rows),
                differences={k:high['constants'][k]-old[k] for k in high['constants'] if k!='quotient'},
                script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
            (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--input',type=Path)
    parser.add_argument('--panels',type=int)
    parser.add_argument('--output',type=Path)
    args = parser.parse_args()
    if args.input:
        worker(args.input,args.panels,args.output)
    else:
        main()
