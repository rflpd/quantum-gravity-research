#!/usr/bin/env python3
"""Mechanical finite-fold identities, not a physical-cap convergence test."""
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-finite-fold-20261026/checks-v1.json'
mp.mp.dps=45


def field(v,z,u=mp.mpf('.3')):
    vp,up=mp.mpf('.7'),mp.mpf('-.2')
    base=mp.cosh(vp)*mp.cosh(u-up)
    eps=mp.exp(-2*v)
    psi=(z+eps/z)/(1-eps)
    aa=mp.coth(v)*base
    return ((aa-mp.sinh(vp)-psi)**(-mp.mpf('.5'))
            -(aa+mp.sinh(vp)-psi)**(-mp.mpf('.5')))/(4*mp.pi*mp.sqrt(2))


def main():
    t,v,r,ta,tb=map(mp.mpf,('.4','1.2','.8','1.7','.6'))
    q=mp.exp(r-v);k=mp.exp(-t-v);rot=mp.exp(1j*(ta-tb))
    weight=lambda theta,x:k*mp.exp(-1j*theta)/(x-k*mp.exp(-1j*theta))**2
    w=1/(4*mp.sinh((t+r+1j*ta)/2)**2)
    measure_error=abs(w/q-weight(ta,q))
    rotation_error=abs(weight(ta,q/rot)/rot-weight(tb,q))
    adverse_rotation=abs(weight(ta,q/rot)-weight(tb,q))
    u0=-mp.exp(-t-v);v0=mp.exp(t-v);s=t+r;angle=mp.mpf('.9')
    def obs(uu):
        vv=-mp.log(-uu*v0)/2
        qq=-mp.exp(s)*uu
        return field(vv,qq*mp.exp(1j*angle))
    direct=mp.diff(obs,u0)
    dq=mp.diff(lambda qq:field(v,qq*mp.exp(1j*angle)),q)
    dv=mp.diff(lambda vv:field(vv,q*mp.exp(1j*angle)),v)
    matched=(q*dq-dv/2)/u0
    adverse=q*dq/u0
    null_error=abs(direct-matched)
    omitted_v_error=abs(direct-adverse)

    circles=[]
    b=mp.mpf(2)
    for time,theta,radial in [('0','1.2','3.1'),('.7','4.3','5'),('2.2','.3','8')]:
        time,theta,radial=map(mp.mpf,(time,theta,radial))
        radius=b*mp.exp(-radial)
        pole=mp.exp(-time-radial-1j*theta)
        integrand=lambda gamma:abs(pole*1j*radius*mp.exp(1j*gamma)
                                  /(radius*mp.exp(1j*gamma)-pole)**2)
        numeric=mp.quad(integrand,[0,mp.pi,2*mp.pi])
        closed=2*mp.pi*b*mp.exp(-time)/(b*b-mp.exp(-2*time))
        # Holomorphic control M(z)=z has exactly a nonzero inner residue.
        control=mp.quad(lambda gamma:pole*(radius*mp.exp(1j*gamma))
                        *1j*radius*mp.exp(1j*gamma)
                        /(radius*mp.exp(1j*gamma)-pole)**2,[0,mp.pi,2*mp.pi])
        target=2*mp.pi*1j*pole
        circles.append({'t':float(time),'v':float(radial),
                        'absolute_weight_error':float(abs(numeric-closed)),
                        'ccw_residue_relative_error':float(abs(control/target-1)),
                        'reversed_orientation_relative_error':float(abs(-control/target-1))})
    gates={'exact_fold_measure':measure_error<mp.mpf('1e-40'),
           'rotated_cut_measure':rotation_error<mp.mpf('1e-40'),
           'full_null_jet':null_error<mp.mpf('1e-40'),
           'omitted_parameter_jet_rejected':omitted_v_error>mp.mpf('1e-3'),
           'missing_ray_jacobian_rejected':adverse_rotation>mp.mpf('1e-3'),
           'circle_weight_and_orientation':all(x['absolute_weight_error']<1e-40
                 and x['ccw_residue_relative_error']<1e-40
                 and x['reversed_orientation_relative_error']>1.9 for x in circles)}
    paths=[Path(__file__).resolve(),ROOT/'docs/holographic_bulk_finite_fold_argument_20261026.md']
    result={'all_pass':all(gates.values()),'gates':gates,
            'measure_error':float(measure_error),'rotation_error':float(rotation_error),
            'null_jet_error':float(null_error),'omitted_v_error':float(omitted_v_error),
            'missing_jacobian_error':float(adverse_rotation),'circles':circles,
            'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
            'scope':'Kernel/jet/Jacobian/circle identities and adverse controls; no actual metric evolution or physical entropy test.'}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 0 if result['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
