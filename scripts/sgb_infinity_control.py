"""Frozen-fit causal control: remove infinity defects without refitting."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_infinity_profile import boundary_data, defects, infinity_jets
from sgb_nullness_profile import horizon_defect, correction_jets
from sgb_kappa_profile import slope_defect, slope_jets
from sgb_omega_profile import omega_profiles, omega_jets
from sgb_spectral_precision_audit import spectral_jets
from sgb_operator_precision_audit import mp_ricci
from sgb_source_precision_audit import source_at
from sgb_kerr_source import metric_function
from sgb_rotating_pilot import local_maps, INPUT as SCALAR
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]


def compute(n, digits):
    path = ROOT/f'data/derived/sgb-covered-radial-sequence-v1/degree-{n}.json'
    fit = json.loads(path.read_text())['rows'][0]
    coeff = np.array(fit['coefficients']).reshape(4,n+1,16)
    scalar = next(v for v in json.loads(SCALAR.read_text())['results'] if v['a']==.85)
    ells = sorted(map(int,scalar['coefficients128']))
    sc = np.array([scalar['coefficients128'][str(ell)] for ell in ells]).T
    fn = metric_function()
    mapping,_ = local_maps()
    rows = []
    with mp.workdps(digits):
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        data = boundary_data(coeff)
        step = mp.power(10,-digits//2)
        for xs in ('.03','.003','.0003','.239','.769','.9993'):
            for us in ('.9346353082573287','.997'):
                x,u = mp.mpf(xs),mp.mpf(us)
                r = rp/x
                jets = [v for field in coeff for v in spectral_jets(field,range(0,31,2),x,u,rp)]
                null = correction_jets(horizon_defect(coeff,30,a,root,rp,u),root,r)
                slope = slope_jets(slope_defect(coeff,30,a,root,rp,u),root,r)
                omega = omega_jets(omega_profiles(coeff,30,a,root,rp,u),root,r)
                horizon = [v+w for v,w in zip(null,slope)]+[mp.mpf(0)]*18
                baseline = [v+w+z for v,w,z in zip(jets,horizon,omega)]
                delta = infinity_jets(defects(data,rp,u),x,rp,root)
                bg = list(map(mp.mpf,fn(a,r,u)))
                m = np.asarray(mapping(a,r,u),dtype=object)
                def action(j):
                    h = [mp.fsum(mp.mpf(m[k,t])*j[t] for t in range(24)) for k in range(112)]
                    ricci = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    return mp.matrix([[mp.im(ricci[i,j])/step for j in range(4)] for i in range(4)])
                base,change = action(baseline),action(delta)
                modified = action([v+w for v,w in zip(baseline,delta)])
                linearity = max(abs(v) for v in modified-base-change)
                assert linearity<mp.mpf('1e-55')
                source,_,_ = source_at(fn,a,r,u,spectral_jets(sc,ells,x,u,rp))
                scale = frame_scale(np.array([[float(x),float(u)]]),4,float(rp))[0]
                vector = lambda tensor: [mp.nstr(tensor[b,c]*mp.mpf(float(w)),40) for (b,c),w in zip(COMPONENTS,scale)]
                old,new = vector(base-source),vector(modified-source)
                rows.append(dict(x=float(x),u=float(u),baseline_vector=old,corrected_vector=new,
                                 baseline_scaled=float(max(abs(mp.mpf(v)) for v in old)),
                                 corrected_scaled=float(max(abs(mp.mpf(v)) for v in new)),
                                 change_vector=vector(change),linearity_error=float(linearity)))
                print(f'n={n} digits={digits} x={xs} u={us} done',flush=True)
    dependencies = ('sgb_infinity_profile','sgb_nullness_profile','sgb_kappa_profile','sgb_omega_profile',
                    'sgb_spectral_precision_audit','sgb_operator_precision_audit','sgb_source_precision_audit',
                    'sgb_kerr_source','sgb_rotating_pilot','sgb_rotating_fit_diagnostics','sgb_rotating_decay_weights','sgb_rotating_clustered')
    paths = [Path(__file__),path,SCALAR]+[ROOT/'scripts'/f'{v}.py' for v in dependencies]
    return dict(n=n,digits=digits,rows=rows,hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Frozen fit, horizon corrections in both arms. Infinity projection only in treatment. Twelve prescribed probes, not global convergence or axis/horizon qualification.')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--n',type=int,choices=(22,26,30),default=30)
    parser.add_argument('--digits',type=int,choices=(90,110),default=90)
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    out = ROOT/f'data/derived/sgb-infinity-control-v1/degree-{args.n}-{args.digits}.json'
    report = compute(args.n,args.digits)
    if args.verify:
        compare(json.loads(out.read_text()),report)
        print('Infinity control replay passed')
    else:
        out.parent.mkdir(parents=True,exist_ok=True)
        with out.open('x') as stream:
            stream.write(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
