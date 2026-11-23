#!/usr/bin/env python3
"""Four-window matter-stress state-change susceptibility, not metric response."""

from functools import lru_cache
import itertools
import json
from pathlib import Path
import numpy as np
from numpy.polynomial import chebyshev as ch
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from massive_horizon_channel_gate import ROOT,sha
from massive_causal_diamond_control import radius,tortoise
from scalar_stress_wick_control import load_input,INPUT_HASH
from scalar_compact_smearing_control import bump
from scalar_state_harmonic_control import coupling

TABLE = ROOT/'data/derived/scalar-causal-interpolation-v1/report.json'
TABLE_HASH = '823dfe3dd74953f503a6fe181b62fdeab7b57910d87809d5665c47aa8ab69136'


@lru_cache(maxsize=16)
def window(n,sigma):
    z,w = leggauss(n)
    return z,w*sigma*bump(sigma*z,sigma)[0]


@lru_cache(maxsize=128)
def temporal(w,n,order):
    z,weights = window(n,.1)
    tau = 3+.1*(z[:,None]-z[None,:])
    q = (tau-3)/.2
    measure = np.outer(weights,weights)*np.exp(-1j*w*tau)
    out = []
    for k in range(order):
        c = np.eye(order)[k]
        g = ch.chebval(q,c)
        gp = ch.chebval(q,ch.chebder(c))/.2
        gpp = ch.chebval(q,ch.chebder(c,2))/.2**2
        out.append(np.sum(measure*(-w*w*g+gpp+2j*w*gp)))
    return np.array(out)


def radial_windows(sample):
    w,ell = sample['omega'],sample['ell']
    start = np.array([complex(*v) for v in sample['radial_checks']['mode_at_3']])
    def rhs(r,y):
        f = 1-2/r
        V = f*(.16+ell*(ell+1)/r**2+2/r**3)
        return [y[1]/f,(V-w*w)*y[0]/f]
    lower = float(radius(tortoise(3)-.02))
    upper = float(radius(tortoise(4)+.02))
    solutions = [solve_ivp(rhs,(3.,end),start,method='DOP853',rtol=2e-11,atol=2e-12,dense_output=True)
                 for end in (lower,upper)]
    if not all(s.success for s in solutions):
        raise RuntimeError('Local radial continuation failed')
    output = {}
    for ns in (48,64):
        z,weights = window(ns,.02)
        basis = ch.chebvander(z,7)
        vectors = []
        for center in (3,4):
            r = radius(tortoise(center)+.02*z)
            u = np.where(r<3,solutions[0].sol(r)[0],solutions[1].sol(r)[0])
            factor = u/(r*r*np.sqrt(4*np.pi*w))
            if center==4:
                factor = np.conj(factor)
            vectors.append((weights*factor)@basis)
        output[ns] = vectors
    # Verify that continuation recovers the independently retained endpoint sample.
    r4 = solutions[1].sol(4)[0]/(4*np.sqrt(4*np.pi*w))
    error = abs(r4-complex(*sample['R'][1]))
    return output,float(error)


def direct_fixture():
    n,order,w = 4,4,.27
    z,weights = window(n,.1)
    zx,wx = window(n,.02)
    rng = np.random.default_rng(431)
    c = rng.normal(size=(order,order,order))*.01
    rx,ry = 1+.1j*zx,1-.2j*zx
    basis = ch.chebvander(zx,order-1)
    xv,yv = (wx*rx)@basis,(wx*ry)@basis
    separated = 2*np.real(np.einsum('abc,a,b,c',c,temporal(w,n,order),xv,yv))
    direct = 0.
    for i,j,k,l in itertools.product(range(n),repeat=4):
        tau = 3+.1*(z[i]-z[j])
        point = ((tau-3)/.2,zx[k],zx[l])
        g = ch.chebval3d(*point,c)
        gp = ch.chebval3d(*point,ch.chebder(c,axis=0))/.2
        gpp = ch.chebval3d(*point,ch.chebder(c,m=2,axis=0))/.2**2
        integrand = 2*np.real(rx[k]*ry[l]*np.exp(-1j*w*tau)*(-w*w*g+gpp+2j*w*gp))
        direct += weights[i]*weights[j]*wx[k]*wx[l]*integrand
    return dict(direct=float(direct),separated=float(separated),error=float(abs(direct-separated)))


def calculate():
    data = load_input()
    raw = TABLE.read_bytes()
    if sha(raw)!=TABLE_HASH:
        raise ValueError('Interpolation table changed')
    tables = json.loads(raw)
    if not tables['all_checks_pass']:
        raise ValueError('Interpolation not validated')
    fixture = direct_fixture()
    if fixture['error']>1e-11:
        raise ValueError('Separable contraction fixture failed')
    lookup,errors = {},[]
    for sample in data['samples']:
        vectors,error = radial_windows(sample)
        lookup[sample['n'],sample['variant'],sample['ell'],sample['index']] = vectors
        errors.append(error)
    coefficients = {(r['ell'],r['grid'],r['nodes']):np.array(r['coefficients']) for r in tables['tables']}
    rows = []
    for nf,variant,nt,ns,order,grid in itertools.product((8,12),(0,1),(64,96),(48,64),(6,8),(256,512)):
        ws,weights = leggauss(nf)
        ws,weights = .22+.1*ws,.1*weights
        terms = []
        for k in (1,2,3):
            total = 0.
            c = coefficients[k,grid,order]
            for ell in (1,2):
                angular = coupling(ell,k)
                if not angular:
                    continue
                for i,w in enumerate(ws):
                    x,y = lookup[nf,variant,ell,i][ns]
                    value = np.einsum('abc,a,b,c',c,temporal(float(w),nt,order),x[:order],y[:order],optimize=True)
                    total += 2*weights[i]/np.expm1(8*np.pi*w)*angular*np.real(value)
            terms.append(float(total))
        rows.append(dict(frequency_nodes=nf,radial_variant=variant,time_nodes=nt,space_nodes=ns,
                         interpolation_nodes=order,causal_grid=grid,partner_imaginary_commutators=terms,
                         imaginary_commutator=sum(terms),susceptibility=-sum(terms)))
    reference = rows[-1]
    comparisons = []
    for k in range(4):
        values = [r['partner_imaginary_commutators'][k] if k<3 else r['imaginary_commutator'] for r in rows]
        ref = values[-1]
        spread = max(abs(v-ref) for v in values)
        tolerance = 1e-14+2e-4*abs(ref)
        comparisons.append(dict(component=k+1 if k<3 else 'total',spread=spread,tolerance=tolerance,passed=spread<tolerance))
    passed = all(c['passed'] for c in comparisons) and max(errors)<1e-10
    return dict(status='FROZEN_FOUR_WINDOW_STATE_CHANGE_RESPONSE_NOT_METRIC_KERNEL',
                script_sha256=sha(Path(__file__).read_bytes()),inputs=dict(radial=INPUT_HASH,table=TABLE_HASH),
                dependencies={n:sha((ROOT/'scripts'/n).read_bytes()) for n in
                              ('scalar_compact_smearing_control.py','scalar_state_harmonic_control.py')},
                direct_fixture=fixture,radial_endpoint_error=max(errors),rows=rows,reference=reference,
                comparisons=comparisons,all_checks_pass=bool(passed),
                settings=dict(mass=.4,band=[.12,.32],occupied_ells=[1,2],partner_ells=[1,2,3],
                              source_center=[0,float(tortoise(4))],readout_center=[3,float(tortoise(3))],
                              time_halfwidth=.1,space_halfwidth=.02,measure='dt dtprime dx dxprime',
                              window_normalization='each window integrates to one; no discrete renormalization'),
                limitations=['Restricted occupation change, not full Unruh state.',
                             'External-source matter susceptibility, not metric coupling or a detector signal.',
                             'Finite-grid diagnostics, not certified continuum error bounds.',
                             'No renormalized contact completion, backreaction or gravitational pole.'])


if __name__=='__main__':
    report = calculate()
    out = ROOT/'data/derived/scalar-smeared-response-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('all_checks_pass','direct_fixture','radial_endpoint_error','reference','comparisons')},indent=2))
    if not report['all_checks_pass']:
        raise AssertionError('Smeared response controls failed; report retained')
