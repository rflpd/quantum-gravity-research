"""Five-frequency bounded extension with explicit rejection gates."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


def angular(omega):
    from direct_wave_angular_gate import solve
    low, high = solve(.7*omega,18), solve(.7*omega,24)
    keys = ('A','lam','s0','s1')
    error = max(abs(low[k]-high[k]) for k in keys)
    assert error < 1e-11
    print(json.dumps(dict(values={k:high[k] for k in keys}, cutoff_error=error)))


def worker(omega, path, output):
    from unittest.mock import patch
    from scipy.optimize import brentq
    from direct_wave_generic_plunge import geometry
    from direct_wave_piecewise_integral import PiecewiseIn
    from direct_wave_quadrature_track import QuadratureTrack
    from direct_wave_horizon_series import series
    from direct_wave_regular_source import regular_source
    import direct_wave_regular_integral as integral
    inputs = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    c = json.loads(inputs.read_text())
    c['quotient'] = np.asarray(c['quotient'])
    ang = json.loads(path.read_text())['values']
    radial = PiecewiseIn(omega,ang['lam'])
    gap = np.geomspace(1e-5,.01,9)
    r = c['rp']+gap
    gap = r-c['rp']
    delta = gap*(2*np.sqrt(.51)+gap)
    star = r+c['rp']/np.sqrt(.51)*np.log(gap/2)-(2-c['rp'])/np.sqrt(.51)*np.log((2*np.sqrt(.51)+gap)/2)
    kh = omega-.7/c['rp']
    phase = np.exp(-1j*kh*star)
    rv,rd = radial.mst(r)
    h = rv/(delta**2*phase)
    hp = rd/(delta**2*phase)-(4*(r-1)-1j*kh*(r*r+.49))/delta*h
    poly = series(.7,omega,2,ang['lam'],12)
    errors = []
    for j,x in enumerate(gap):
        args = (.7,c['energy'],c['angular'],omega,2,ang['lam'],ang['s0'],ang['s1'])
        ref = regular_source(x,*args,h[j],hp[j])
        errors.append(float(abs(regular_source(x,*args,poly(x),poly.deriv()(x))/ref-1)))
    assert max(errors)<1e-8
    end = brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track = QuadratureTrack(c,end,.005,32)
    rows = []
    with patch.object(integral,'angular_for',lambda w:ang):
        for panels in (64,128):
            row,arrays = integral.calculate(omega,-75,.01,12,panels,track,c)
            target = output.with_name(output.stem+f'_{panels}.npz')
            np.savez(target,**arrays)
            row.update(arrays=str(target),arrays_sha256=hashlib.sha256(target.read_bytes()).hexdigest())
            rows.append(row)
    a,b = [complex(*r['integral']) for r in rows]
    result = dict(omega=omega,rows=rows,horizon_error=max(errors),join_errors=radial.join_errors,
                  sampling_absolute=abs(b-a),sampling_relative=abs(b-a)/abs(b),
                  accepted_sampling=abs(b-a)/abs(b)<1e-8)
    output.write_text(json.dumps(result,indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-frequency-extension-v1')
    out.mkdir(exist_ok=False)
    rows = []
    env = {**os.environ,'OPENBLAS_NUM_THREADS':'1','OMP_NUM_THREADS':'1'}
    for omega in (-1.,-.2,.1,.9,1.2):
        path = out/f'angular_{omega}.json'
        output = out/f'case_{omega}.json'
        row = dict(omega=omega)
        try:
            ang = subprocess.run(['.tools/direct-wave/bin/python',__file__,'--angular','--omega',str(omega)],
                                 capture_output=True,text=True,timeout=30,env=env)
            assert ang.returncode==0,ang.stderr
            json.loads(ang.stdout)
            path.write_text(ang.stdout)
            run = subprocess.run(['.tools/pybhpt/bin/python',__file__,'--omega',str(omega),
                                  '--input',str(path),'--output',str(output)],
                                 capture_output=True,text=True,timeout=60,env=env)
            row.update(exit_code=run.returncode,stderr=run.stderr,status='complete' if run.returncode==0 else 'rejected')
            if run.returncode==0:
                row.update(json.loads(output.read_text()))
        except subprocess.TimeoutExpired:
            row['status']='timeout_child_killed_and_reaped'
        rows.append(row)
        paths = [Path(__file__),Path('scripts/direct_wave_regular_integral.py'),
                 Path('scripts/direct_wave_quadrature_track.py'),Path('scripts/direct_wave_horizon_series.py'),
                 Path('scripts/direct_wave_piecewise_integral.py'),Path('scripts/direct_wave_angular_gate.py'),
                 Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
        report = dict(rows=rows,batch_terminal=len(rows)==5,
                      hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps(row),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--angular',action='store_true')
    p.add_argument('--omega',type=float)
    p.add_argument('--input',type=Path)
    p.add_argument('--output',type=Path)
    args=p.parse_args()
    if args.angular:
        angular(args.omega)
    elif args.input:
        worker(args.omega,args.input,args.output)
    else:
        main()
