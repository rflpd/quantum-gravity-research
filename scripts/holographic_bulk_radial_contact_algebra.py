#!/usr/bin/env python3
"""Exact candidate checks; record physical eligibility separately from algebra."""
import hashlib
import json
from pathlib import Path
import time

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-bulk-radial-contact-algebra-v1'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def allzero(values):
    return all(s.simplify(v) == 0 for v in values)


def main():
    start = time.monotonic()
    OUT.mkdir(exist_ok=False)
    names = [
        'scripts/holographic_bulk_radial_contact_algebra.py',
        'docs/holographic_bulk_radial_contact_candidate_20261024.md',
        'docs/holographic_bulk_radial_contact_algebra_protocol_20261024.md',
        'docs/holographic_bulk_radial_symmetric_form_20261024.md',
        'docs/holographic_bulk_fg_einstein_reduction_20261024.md',
        'data/derived/holographic-citation-followup-v1/2512.11754v2.txt',
    ]
    inputs = {n: sha(ROOT/n) for n in names}
    (OUT/'script.py').write_bytes(Path(__file__).read_bytes())
    k, w, kap = s.symbols('k omega_E kappa', real=True, nonzero=True)
    a, b, c = s.symbols('Mxx Mxt Mtt', real=True)
    p = s.Matrix([k,w])
    m = s.Matrix([[a,b],[b,c]])
    q = kap*(s.eye(2)*s.trace(m)-m)
    p2 = k*k+w*w
    moment_residual = s.expand(p2*s.trace(q)-(p.T*q*p)[0]-kap*(p.T*m*p)[0])
    v = s.Matrix([k*k,k*w,w*w])
    pole = v*v.T/p2
    contact = s.Matrix([[0,0,k*k],[0,k*k,k*w],[k*k,k*w,w*w-k*k]])
    proper = s.Matrix([[k**4,k**3*w,-k**4],
                       [k**3*w,-k**4,-k**3*w],
                       [-k**4,-k**3*w,k**4]])/p2
    source = s.Matrix([a,2*b,c])
    source_expected = (p.T*m*p)[0]**2/p2
    source_actual = (source.T*pole*source)[0]
    bad = s.Matrix([a,b,c])
    bad_residual = s.factor((bad.T*pole*bad)[0]-source_expected)
    checks = {
        'transverse_moment_identity': moment_residual == 0,
        'polynomial_division': allzero(pole-contact-proper),
        'mixed_tensor_multiplicity': s.simplify(source_actual-source_expected) == 0,
        'missing_mixed_copy_rejected': bad_residual != 0,
        'dropping_ordering_contacts_rejected': not allzero(pole-proper),
    }
    # For tau>0 the omega integral is obtained at omega=i E, E=|k|.
    # Take a fixed chirality k=eta E, eta^2=1, to avoid hidden absolute-value rules.
    E = s.symbols('E', positive=True)
    wick = s.diag(1,s.I,-1)
    residue_rows=[]
    for eta in (-1,1):
        numerator = (proper*p2).subs({k:eta*E,w:s.I*E})
        continued = s.simplify(wick*numerator*wick)
        amp = s.Matrix([-E*E,eta*E*E,-E*E])
        # The two Fourier legs have opposite spatial momenta, and the
        # real Lorentzian mode-amplitude outer product is the covariance.
        good=allzero(continued-amp*amp.T)
        residue_rows.append({'chirality':eta,'matches_mode_outer_product':good})
    checks['both_lorentzian_residues'] = all(r['matches_mode_outer_product'] for r in residue_rows)

    # Independent full 3D background connection and all five P-tensor terms.
    t,z,x = s.symbols('t z x', real=True)
    coords=(t,z,x)
    metric=s.diag(-1,1,1)/z**2
    inv=s.diag(-1,1,1)*z**2
    gam={}
    for aa in range(3):
        for bb in range(3):
            for cc in range(3):
                value=s.simplify(sum(inv[aa,d]*(s.diff(metric[d,cc],coords[bb])+
                    s.diff(metric[d,bb],coords[cc])-s.diff(metric[bb,cc],coords[d]))/2
                    for d in range(3)))
                if value != 0: gam[aa,bb,cc]=value

    def covder(h):
        return {(d,e,f):s.simplify(s.diff(h[e,f],coords[d])-
                    sum(gam.get((r,d,e),0)*h[r,f]+gam.get((r,d,f),0)*h[e,r]
                        for r in range(3)))
                for d in range(3) for e in range(3) for f in range(3)}

    def current(h1,h2):
        dh1,dh2=covder(h1),covder(h2)
        out=[]
        for aa in range(3):
            value=0
            for bb in range(3):
                for cc in range(3):
                    for d in range(3):
                        for e in range(3):
                            for f in range(3):
                                pp=(inv[aa,e]*inv[bb,f]*inv[cc,d]
                                    -inv[aa,d]*inv[bb,e]*inv[cc,f]/2
                                    -inv[aa,bb]*inv[cc,d]*inv[e,f]/2
                                    -inv[aa,e]*inv[bb,cc]*inv[f,d]/2
                                    +inv[aa,d]*inv[bb,cc]*inv[e,f]/2)
                                if pp != 0:
                                    value += pp*(h1[bb,cc]*dh2[d,e,f]-h2[bb,cc]*dh1[d,e,f])
            out.append(s.simplify(value/kap))
        return s.Matrix(out)

    F,G,J=s.Function('F'),s.Function('G'),s.Function('J')
    vp=s.Matrix([1,0,1]); vm=s.Matrix([1,0,-1])
    h1=F(t+x)*vp*vp.T
    h2=G(t+x)*vp*vp.T
    h3=J(t-x)*vm*vm.T
    same=current(h1,h2)
    opposite=current(h1,h3)
    product=F(t+x)*J(t-x)
    expected=s.Matrix([2*z**6*s.diff(product,x)/kap,0,
                       -2*z**6*s.diff(product,t)/kap])
    checks['same_chirality_current_computed_zero']=allzero(same)
    checks['opposite_chirality_current_identity']=allzero(opposite-expected)
    checks['opposite_chirality_control_nonzero']=not allzero(opposite)
    sigma=s.exp(-s.I*E*t+s.I*E*x)
    norm=s.simplify(s.I*(s.conjugate(sigma)*s.diff(sigma,t)-
                         sigma*s.diff(s.conjugate(sigma),t)))
    checks['boundary_scalar_positive_norm_density']=s.simplify(norm-2*E)==0
    checks['inputs_unchanged']=all(sha(ROOT/n)==h for n,h in inputs.items())
    report={
        'inputs':inputs,'checks':checks,'algebra_checks_pass':all(checks.values()),
        'moment_residual':str(moment_residual),
        'missing_mixed_copy_residual':str(bad_residual),
        'ordering_polynomial':str(contact),'residue_checks':residue_rows,
        'current_definition':'P^(abcdef)*(h1_bc nabla_d h2_ef-h2_bc nabla_d h1_ef)/kappa; primary 3.12-3.13',
        'coordinates':['t','z','x'],
        'same_chirality_current':[str(q) for q in same],
        'opposite_chirality_current':[str(q) for q in opposite],
        'boundary_scalar_norm_density':str(norm),
        'raw_FG_mode_current_identification_eligible':False,
        'eligibility_reason':'Raw FG same-chirality Einstein current is zero while the candidate boundary scalar has nonzero norm. A regular metric representative and appropriate boundary/current completion are not supplied by the pole factorization.',
        'actual_selected_source_residual_computed':False,
        'physical_covariance_established':False,'entropy_complete':False,
        'seconds':time.monotonic()-start,'workers':1,
    }
    report['artifacts']={'script.py':sha(OUT/'script.py')}
    with (OUT/'report.json').open('x') as f:
        json.dump(report,f,indent=2);f.write('\n')
    print(json.dumps({'algebra_checks_pass':report['algebra_checks_pass'],
        'checks':checks,'raw_FG_mode_current_identification_eligible':False,
        'seconds':report['seconds']}),flush=True)
    raise SystemExit(0 if report['algebra_checks_pass'] else 1)


if __name__=='__main__':
    main()
