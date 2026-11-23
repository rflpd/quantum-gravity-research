#!/usr/bin/env python3
"""Finite-band horizon-sector stress commutator; not a local response kernel."""

from concurrent.futures import ProcessPoolExecutor
import json
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
import massive_submass_radial_control as radial
from massive_horizon_channel_gate import ROOT,sha,source
from axial_scalar_projection_control import coefficient
from scalar_stress_bose_control import scattering_angular,analytic


def grid(n):
    x,w = leggauss(n)
    return .22+.10*x,.10*w


def mode_job(job):
    n,variant,ell,index,w = job
    outer,offset = ((90.,.003),(120.,.001))[variant]
    result = radial.solve(.4,w,ell,outer,offset,6)
    y3 = np.array([complex(*z) for z in result['mode_at_3']])
    def rhs(r,y):
        f = 1-2/r
        V = f*(.4**2+ell*(ell+1)/r**2+2/r**3)
        return [y[1]/f,(V-w*w)*y[0]/f]
    step = solve_ivp(rhs,(3.,4.),y3,method='DOP853',rtol=2e-11,atol=2e-12)
    if not step.success:
        raise RuntimeError(step.message)
    modes = np.array([y3[0]/3,step.y[0,-1]/4])/np.sqrt(4*np.pi*w)
    return dict(n=n,variant=variant,ell=ell,index=index,omega=w,
                R=[[z.real,z.imag] for z in modes],radial_checks=result)


def integrate(samples,n,variant,state,t=3.,swap=False):
    ws,weights = grid(n)
    lookup = {(r['ell'],r['index']):np.array([complex(*z) for z in r['R']])
              for r in samples if r['n']==n and r['variant']==variant}
    total = np.zeros(2,dtype=complex)
    for i,wi in enumerate(ws):
        for j,wj in enumerate(ws):
            ri,rj = lookup[1,i],lookup[2,j]
            ni,nj = (0.,0.) if state=='vacuum' else (1/np.expm1(8*np.pi*wi),1/np.expm1(8*np.pi*wj))
            for mi in (-1,1):
                pair = -1j*(wi-wj)*coefficient(1,mi,2,-mi)*ri*rj
                scatter = 1j*(wi+wj)*scattering_angular(1,mi,2,mi)*np.conj(ri)*rj
                if swap:
                    pair,scatter = pair[::-1],scatter[::-1]
                total[0] += weights[i]*weights[j]*analytic(t,wi,wj,ni,nj,*pair,0,0)
                total[1] += weights[i]*weights[j]*analytic(t,wi,wj,ni,nj,0,0,*scatter)
    return total


def calculate():
    receipt = source()
    thresholds = dict(absolute=1e-15,relative=1e-4,radial_direction=2e-7,flux=1e-9,reflection=1e-10)
    jobs = [(n,v,ell,i,float(w)) for n in (8,12) for v in (0,1)
            for ell in (1,2) for i,w in enumerate(grid(n)[0])]
    with ProcessPoolExecutor(max_workers=8) as pool:
        samples = list(pool.map(mode_job,jobs))
    rows = []
    for state in ('vacuum','unruh_horizon'):
        for n in (8,12):
            for v in (0,1):
                terms = integrate(samples,n,v,state)
                reverse = integrate(samples,n,v,state,t=-3.,swap=True)
                row = dict(state=state,n=n,variant=v,
                           pair_commutator=[terms[0].real,terms[0].imag],
                           scattering_commutator=[terms[1].real,terms[1].imag],
                           commutator=[sum(terms).real,sum(terms).imag],
                           susceptibility=float((1j*sum(terms)).real),
                           reversal_error=float(max(abs(terms+reverse))))
                rows.append(row)
                print(json.dumps(row),flush=True)
    checks = []
    for state in ('vacuum','unruh_horizon'):
        subset = [r for r in rows if r['state']==state]
        reference = subset[-1]
        for key in ('pair_commutator','scattering_commutator','commutator'):
            ref = complex(*reference[key])
            difference = max(abs(complex(*r[key])-ref) for r in subset)
            tolerance = thresholds['absolute']+thresholds['relative']*abs(ref)
            checks.append(dict(state=state,component=key,difference=difference,tolerance=tolerance,
                               passed=bool(difference<tolerance)))
    radial_pass = all(s['radial_checks']['direction_difference']<thresholds['radial_direction']
                      and s['radial_checks']['flux_max']<thresholds['flux']
                      and s['radial_checks']['reflection_modulus_error']<thresholds['reflection'] for s in samples)
    return dict(status='FILTERED_HORIZON_STRESS_PILOT_NOT_FULL_RESPONSE',source=receipt,
                script_sha256=sha(Path(__file__).read_bytes()),
                dependencies={name:sha((ROOT/'scripts'/name).read_bytes()) for name in
                              ('massive_submass_radial_control.py','axial_scalar_projection_control.py','scalar_stress_bose_control.py')},
                workers=8,radial_jobs=len(jobs),samples=samples,rows=rows,checks=checks,thresholds=thresholds,
                settings=dict(mM=.4,frequency_band=[.12,.32],radii=[3,4],time=3,external_mode=[2,0],internal_ells=[1,2]),
                all_checks_pass=bool(radial_pass and all(c['passed'] for c in checks)
                                     and max(r['reversal_error'] for r in rows)<1e-15),
                limitations=['Finite frequency/angular filter, not the full local stress.',
                             'Horizon sector only; no complete Unruh mode sum or contact terms.',
                             'Susceptibility uses H_int=-J*Q; not a metric-source normalization.',
                             'No gravitational pole, detector prediction or novelty claim.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-filtered-stress-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'report':str(out),'all_checks_pass':report['all_checks_pass'],'checks':report['checks']}))
    if not report['all_checks_pass']:
        raise AssertionError('Filtered response failed; report retained')
