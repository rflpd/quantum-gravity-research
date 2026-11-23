"""Fresh exterior probes for the controlled angular sequence."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np
import sympy as s

from sgb_nullness_profile import horizon_defect,correction_jets
from sgb_kappa_profile import kappa,slope_defect,slope_jets
from sgb_omega_profile import omega_profiles,omega_jets
from sgb_spectral_precision_audit import spectral_jets
from sgb_operator_precision_audit import mp_ricci
from sgb_source_precision_audit import source_at
from sgb_kerr_source import metric_function
from sgb_rotating_pilot import local_maps,INPUT as SCALAR
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_rotating_decay_weights import frame_scale
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT/'data/derived/sgb-axis-chebyshev-fit-v1/report.json'
OUT = ROOT/'data/derived/sgb-ingoing-omega-profile-v1/exterior-audit.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--lmax',type=int,choices=(22,26,30),required=True)
    args = parser.parse_args()
    INPUT = ROOT/f'data/derived/sgb-asymptotic-coefficient-fit-v1/degree-{args.lmax}.json'
    OUT = ROOT/f'data/derived/sgb-asymptotic-coefficient-exterior-v1/degree-{args.lmax}.json'
    r,p = s.symbols('r p',positive=True)
    f = 3*p*p/r**2-2*p**3/r**3
    assert s.simplify(f.subs(r,p))==1
    assert s.simplify(s.diff(f,r).subs(r,p))==0
    assert s.limit(f,r,s.oo)==s.limit(r*f,r,s.oo)==0
    g = p**3/r**2-p**4/r**3
    assert s.simplify(g.subs(r,p))==0
    assert s.simplify(s.diff(g,r).subs(r,p))==1
    assert s.limit(g,r,s.oo)==s.limit(r*g,r,s.oo)==0
    sigma,S = s.symbols('sigma S',nonzero=True)
    a0 = sigma*(p-1)/(2*p*p)
    assert s.simplify(-(p-1)/(4*p)*S/a0+p*S/(2*sigma))==0
    fit = json.loads(INPUT.read_text())['rows'][0]
    coeff = np.array(fit['coefficients']).reshape(4,fit['n']+1,fit['lmax']//2+1)
    scalar = next(row for row in json.loads(SCALAR.read_text())['results'] if row['a']==.85)
    ells = sorted(map(int,scalar['coefficients128']))
    sc = np.array([scalar['coefficients128'][str(ell)] for ell in ells]).T
    fn = metric_function()
    mapping,_ = local_maps()
    rows,jet_errors,linear_errors,horizon_errors = [],[],[],[]
    coupled_errors,omega_jet_errors = [],[]
    with mp.workdps(90):
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        for xs in ('.053','.239','.487','.769','.981','.9993'):
            for us in ('.319','.953'):
                x,u = mp.mpf(xs),mp.mpf(us)
                rv = rp/x
                defect = horizon_defect(coeff,fit['lmax'],a,root,rp,u)
                slope = slope_defect(coeff,fit['lmax'],a,root,rp,u)
                delta = [v+w for v,w in zip(correction_jets(defect,root,rv),slope_jets(slope,root,rv))]
                corrected_kappa = kappa(coeff,fit['lmax'],a,root,rp,u)-root*slope[0]/(2*(root*root+a*a*u*u))
                horizon_errors.append(float(abs(corrected_kappa-kappa(coeff,fit['lmax'],a,root,rp,mp.mpf(0)))))
                radial = lambda z: 3*root**2/z**2-2*root**3/z**3
                expected = [radial(rv)*defect[0],mp.diff(radial,rv)*defect[0],
                            radial(rv)*defect[1],mp.diff(radial,rv,2)*defect[0],
                            mp.diff(radial,rv)*defect[1],radial(rv)*defect[2]]
                radial_slope = lambda z: root**3/z**2-root**4/z**3
                extra = [radial_slope(rv)*slope[0],mp.diff(radial_slope,rv)*slope[0],
                         radial_slope(rv)*slope[1],mp.diff(radial_slope,rv,2)*slope[0],
                         mp.diff(radial_slope,rv)*slope[1],radial_slope(rv)*slope[2]]
                expected = [v+w for v,w in zip(expected,extra)]
                jet_errors.append(float(max(abs(v-w) for v,w in zip(delta,expected))))
                # Check angular defect derivatives against direct differentiation.
                direct = lambda v: horizon_defect(coeff,fit['lmax'],a,root,rp,v)[0]
                assert abs(mp.diff(direct,u)-defect[1])<mp.mpf('1e-65')
                assert abs(mp.diff(direct,u,2)-defect[2])<mp.mpf('1e-65')
                jets = [v for field in coeff for v in spectral_jets(field,range(0,fit['lmax']+1,2),x,u,rp)]
                profiles = omega_profiles(coeff,fit['lmax'],a,root,rp,u)
                omega = omega_jets(profiles,root,rv)
                correction = [v+w for v,w in zip(delta+[mp.mpf(0)]*18,omega)]
                boundary = omega_jets(profiles,root,root)
                sigma_h = root*root+a*a*u*u
                kh = a*a*(1-u*u)/sigma_h
                def K(z):
                    sigma = z*z+a*a*u*u
                    return 4*a*a*z*z*(1-u*u)/(sigma*(sigma*(z*z+a*a)+2*a*a*z*(1-u*u)))
                kp = mp.diff(K,root)
                a0 = sigma_h*(root-1)/(2*root*root)
                delta_null = -boundary[0]+kh*2*boundary[6]
                delta_kappa = (root-1)/(4*root)*(-boundary[1]+kp*2*boundary[6]+kh*2*boundary[7])/a0
                # The added H2 horizon value must be exactly the negative variation.
                e = profiles[0][0]
                coupled_errors.append(float(max(abs(delta_null),abs(delta_kappa),abs(boundary[6]-e))))
                if xs=='.053':
                    for field in (0,1):
                        value = lambda rr,uu: omega_jets(omega_profiles(coeff,fit['lmax'],a,root,rp,uu),root,rr)[6*field]
                        for j,orders in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                            omega_jet_errors.append(float(abs(omega[6*field+j]-mp.diff(value,(rv,u),orders))))
                bg = list(map(mp.mpf,fn(a,rv,u)))
                m = np.asarray(mapping(a,rv,u),dtype=object)
                def action(j):
                    h = [mp.fsum(mp.mpf(m[k,t])*j[t] for t in range(24)) for k in range(112)]
                    step = mp.mpf('1e-45')
                    ricci = mp_ricci([v+mp.j*step*w for v,w in zip(bg,h)])
                    return mp.matrix([[mp.im(ricci[i,j])/step for j in range(4)] for i in range(4)])
                base = action(jets)
                change = action(correction)
                modified = action([v+w for v,w in zip(jets,correction)])
                linear_errors.append(float(max(abs(v) for v in modified-base-change)))
                source,_,_ = source_at(fn,a,rv,u,spectral_jets(sc,ells,x,u,rp))
                old,new = base-source,modified-source
                scale = frame_scale(np.array([[float(x),float(u)]]),4,float(rp))[0]
                scaled = lambda tensor: max(abs(tensor[b,c])*mp.mpf(float(w)) for (b,c),w in zip(COMPONENTS,scale))
                rows.append(dict(x=float(x),u=float(u),baseline_scaled=float(scaled(old)),
                                 corrected_scaled=float(scaled(new)),change_scaled=float(scaled(change)),
                                 correction_jet_max=float(max(abs(v) for v in correction))))
        assert max(coupled_errors)<1e-65
        assert max(omega_jet_errors)<1e-65
        assert max(horizon_errors)<1e-65
        assert max(jet_errors)<1e-65
        assert max(linear_errors)<1e-55
    paths = [Path(__file__),INPUT,SCALAR]+[ROOT/'scripts'/name for name in
        ('sgb_omega_profile.py','sgb_kappa_profile.py','sgb_nullness_profile.py','sgb_spectral_precision_audit.py','sgb_operator_precision_audit.py',
         'sgb_source_precision_audit.py','sgb_kerr_source.py','sgb_rotating_pilot.py',
         'sgb_rotating_fit_diagnostics.py','sgb_rotating_decay_weights.py','sgb_rotating_clustered.py')]
    report = dict(n=fit['n'],lmax=fit['lmax'],rows=rows,max_coupled_boundary_error=max(coupled_errors),max_omega_jet_error=max(omega_jet_errors),symbolic_profile=str(f),symbolic_slope_profile=str(g),max_horizon_kappa_error=max(horizon_errors),symbolic_boundary_checks=True,
                  max_profile_jet_error=max(jet_errors),max_linearity_error=max(linear_errors),
                  max_baseline_scaled=max(r['baseline_scaled'] for r in rows),
                  max_corrected_scaled=max(r['corrected_scaled'] for r in rows),
                  max_change_scaled=max(r['change_scaled'] for r in rows),
                  scope='12 fresh exterior probes common to the angular sequence and profile identities. Not convergence, complete boundary audit or metric qualification. Frame scaling is not an exact horizon tetrad.',
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Angular exterior replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
