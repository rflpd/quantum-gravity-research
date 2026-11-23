"""Matched startup spectra on a bounded positive-frequency band."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

import numpy as np


def worker(omega, angular_path, output):
    from unittest.mock import patch
    from scipy.optimize import brentq
    from scipy.special import betainc
    import direct_wave_regular_integral as integral
    from direct_wave_generic_plunge import geometry
    from direct_wave_quadrature_track import QuadratureTrack
    from direct_wave_startup_partition import merged_breaks, pair
    from direct_wave_horizon_series import series
    from direct_wave_piecewise_integral import PiecewiseIn
    from direct_wave_regular_source import regular_source
    c = json.loads(Path('data/derived/direct-wave-input-precision-v1/rebuilt.json').read_text())
    c['quotient'] = np.asarray(c['quotient'])
    angular = json.loads(angular_path.read_text())['values']
    radial = PiecewiseIn(omega,angular['lam'])
    poly = series(.7,omega,2,angular['lam'],12)
    r = c['rp']+np.array([.005,.01])
    gap = r-c['rp']
    delta = gap*(2*np.sqrt(.51)+gap)
    star = r+c['rp']/np.sqrt(.51)*np.log(gap/2)-(2-c['rp'])/np.sqrt(.51)*np.log((2*np.sqrt(.51)+gap)/2)
    kh = omega-.7/c['rp']
    factor = delta**2*np.exp(-1j*kh*star)
    rv,rd = radial.mst(r)
    h = rv/factor
    hp = rd/factor-(4*(r-1)-1j*kh*(r*r+.49))/delta*h
    errors = []
    for j,x in enumerate(gap):
        args = (.7,c['energy'],c['angular'],omega,2,angular['lam'],angular['s0'],angular['s1'])
        expected = regular_source(x,*args,h[j],hp[j])
        errors.append(float(abs(regular_source(x,*args,poly(x),poly.deriv()(x))/expected-1)))
    assert max(errors)<1e-8
    end = brentq(lambda y:geometry(y,c)[2]+80,0,20)
    track = QuadratureTrack(c,end,.005,32)
    boundaries = [brentq(lambda y:track.sol(y)[0]-t,0,end) for t in (30,60,90)]
    grid,window = integral.panel_grid,integral.window
    rows = []
    for panels in (64,128):
        with patch.object(integral,'angular_for',lambda w:angular), \
             patch.object(integral,'window',lambda t,s:window(t*2,s)), \
             patch.object(integral,'panel_grid',lambda b,n,k:grid(merged_breaks([*b,*boundaries]),n,k)):
            _,arrays = integral.calculate(omega,-75,.01,12,panels,track,c)
        time = track.sol(arrays['y'])[0]
        base = betainc(4,4,np.clip(time/30,0,1))
        assert np.all(base>0)
        totals = [pair(np.sum(arrays['weights']*arrays['integrand']*
                  betainc(4,4,np.clip(time/d,0,1))/base)) for d in (30,60,90)]
        path = output.with_name(output.stem+f'_{panels}.npz')
        np.savez(path,**arrays,time=time)
        rows.append(dict(panels=panels,totals=totals,arrays=str(path),
                         arrays_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    a,b = [np.array([complex(*v) for v in r['totals']]) for r in rows]
    result = dict(omega=omega,rows=rows,horizon_error=max(errors),
                  sampling_relative=(abs(b-a)/abs(b)).tolist(),durations=[30,60,90])
    output.write_text(json.dumps(result,indent=2)+'\n')


def main():
    out = Path('data/derived/direct-wave-matched-band-v1')
    out.mkdir(exist_ok=False)
    env = {**os.environ,'OMP_NUM_THREADS':'1','OPENBLAS_NUM_THREADS':'1'}
    rows = []
    for i in range(1,10):
        omega = i/10
        angular_path,output = out/f'angular_{i}.json',out/f'case_{i}.json'
        row = dict(omega=omega)
        try:
            angular = subprocess.run(['.tools/direct-wave/bin/python','scripts/direct_wave_frequency_extension.py',
                '--angular','--omega',str(omega)],capture_output=True,text=True,timeout=30,env=env)
            assert angular.returncode==0,angular.stderr
            json.loads(angular.stdout)
            angular_path.write_text(angular.stdout)
            result = subprocess.run(['.tools/pybhpt/bin/python',__file__,'--omega',str(omega),
                '--angular',str(angular_path),'--output',str(output)],capture_output=True,text=True,timeout=60,env=env)
            row.update(exit_code=result.returncode,stderr=result.stderr)
            if result.returncode==0:
                row.update(json.loads(output.read_text()))
        except subprocess.TimeoutExpired:
            row['status']='timeout_child_killed_and_reaped'
        rows.append(row)
        paths = [Path(__file__),Path('scripts/direct_wave_regular_integral.py'),
                 Path('scripts/direct_wave_startup_partition.py'),Path('scripts/direct_wave_frequency_extension.py'),
                 Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')]
        report = dict(rows=rows,batch_terminal=len(rows)==9,
            scope='Positive band 0.1..0.9 only; not a complete waveform or radiation energy',
            hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
        (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
        print(json.dumps({k:v for k,v in row.items() if k!='rows'}),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--omega',type=float)
    parser.add_argument('--angular',type=Path)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    if args.angular:
        worker(args.omega,args.angular,args.output)
    else:
        main()
