#!/usr/bin/env python3
"""Check image/radiation identities and separated-cut flux cancellation.

Point-source kernel controls test algebra, not the actual-source continuum
domain, coincident-angle theorem, or the full gravitational response.
"""
import hashlib
import json
from pathlib import Path
import mpmath as mp

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/derived/holographic-horizon-profile-20261026/checks-v1.json'
mp.mp.dps=45
C=1/(4*mp.pi*mp.sqrt(2))


def h(z, roots, order=0):
    factor=[1,mp.mpf(1)/2,mp.mpf(3)/4][order]
    power=-mp.mpf(1)/2-order
    return C*factor*((roots[0]-z)**power-(roots[1]-z)**power)


def disc_pair(roots, fun):
    # q=a+t^2 resolves the integrable inverse-square-root discontinuity.
    return 4j*C*(mp.quad(lambda t:fun(roots[0]+t*t),[0,1,mp.inf])
                 -mp.quad(lambda t:fun(roots[1]+t*t),[0,1,mp.inf]))


def main():
    kg=[]
    for z in [mp.mpf('1.3'),mp.mpf('2.7'),mp.mpc('1.1','.7')]:
        f=lambda x:h(x,(-1,1))
        # Use HP1's Z-minus-root order, independent of H(z)'s cut convention.
        g=lambda x:C*((x-1)**(-mp.mpf('.5'))-(x+1)**(-mp.mpf('.5')))
        residual=(z*z-1)*mp.diff(g,z,2)+3*z*mp.diff(g,z)+mp.mpf('.75')*g(z)
        kg.append(float(abs(residual)))
    flux=[]
    for al_s in ['.37','1.2','3.7','5.8']:
        al=mp.mpf(al_s)
        e=mp.exp(1j*al)
        aa=tuple(map(mp.mpf,('.7','1.9')))
        bb=tuple(map(mp.mpf,('.5','2.6')))
        # Distributional derivative pairing, defined by integration by parts.
        ia=-e*disc_pair(aa,lambda q:h(e*q,bb,2))
        ib=-disc_pair(bb,lambda q:h(q/e,aa,2))/e
        scale=abs(ia)+abs(ib/e)
        flux.append({'alpha':al_s,'first_term':[float(ia.real),float(ia.imag)],
                     'second_rotated':[float((ib/e).real),float((ib/e).imag)],
                     'relative_residual':float(abs(ia+ib/e)/scale),
                     'adverse_missing_ray_jacobian':float(abs(ia+ib)/scale)})

    radiation=[]
    for q_s,al_s,u_s,vp_s,up_s in [('1.4','.8','.3','.7','-.2'),
                                   ('.6','4.2','-.7','1.1','.4')]:
        q,al,u,vp,up=map(mp.mpf,(q_s,al_s,u_s,vp_s,up_s))
        base=mp.cosh(vp)*mp.cosh(u-up)
        roots=(base-mp.sinh(vp),base+mp.sinh(vp))
        target=lambda qq:h(qq*mp.exp(1j*al),roots)
        rows=[]
        for vi in [6,12,24]:
            v=mp.mpf(vi)
            def exact(qq):
                rr=v+mp.log(qq)
                zz=(mp.cosh(v)*base-mp.cosh(rr+1j*al))/(mp.sinh(v)*mp.sinh(vp))
                return C*((zz-1)**(-mp.mpf('.5'))-(zz+1)**(-mp.mpf('.5')))/mp.sqrt(mp.sinh(vp))
            def reduced(qq):
                eps=mp.exp(-2*v)
                zet=(qq*mp.exp(1j*al)+eps/qq*mp.exp(-1j*al))/(1-eps)
                av=(mp.coth(v)*base-mp.sinh(vp),mp.coth(v)*base+mp.sinh(vp))
                return h(zet,av)
            rows.append({'v':vi,'exact_reduction_error':float(abs(exact(q)-reduced(q))),
                         'profile_relative_error':float(abs(exact(q)/target(q)-1)),
                         'q_jet_relative_error':float(abs(mp.diff(exact,q)/mp.diff(target,q)-1))})
        radiation.append({'q':q_s,'alpha':al_s,'rows':rows})
    gates={'scalar_equation':max(kg)<1e-40,
           'separated_cut_flux':max(x['relative_residual'] for x in flux)<1e-30,
           'adverse_jacobian_rejected':min(x['adverse_missing_ray_jacobian'] for x in flux)>.1,
           'finite_v_image_reduction':max(r['exact_reduction_error'] for x in radiation for r in x['rows'])<1e-40,
           'radiation_first_jet_limit':max(x['rows'][-1]['q_jet_relative_error'] for x in radiation)<1e-18}
    inputs=[Path(__file__).resolve(),ROOT/'docs/holographic_bulk_horizon_profile_argument_20261026.md']
    result={'all_pass':all(gates.values()),'gates':gates,'kg_residuals':kg,
            'signed_flux':flux,'radiation':radiation,
            'input_sha256':{str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in inputs},
            'scope':'Mechanical kernel and distributional contour controls; no actual-source domain or full cap/fold convergence inferred.'}
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 0 if result['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
