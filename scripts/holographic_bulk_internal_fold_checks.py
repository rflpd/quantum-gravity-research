#!/usr/bin/env python3
"""Independent finite-matrix checks of IF3; not an AdS continuum test.

Protocol: compare the three ordered spectral terms with a central
difference of the exact nonlinear matrix functional and with direct
real-modular integration of three exponential Frechet derivatives.
Retain exact degeneracies, complex Hermitian noncommuting inputs, both
oriented internal branches, and the fixed four-state adverse control.
"""
import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
import numpy as np
from scipy.integrate import quad_vec
from scipy.linalg import eigh, expm, expm_frechet

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/holographic-bulk-internal-fold-20261026/checks-v1.json'
INPUTS = ['docs/holographic_bulk_internal_fold_spectral_review_20261026.md',
          'docs/holographic_bulk_internal_preparation_derivative_20261025.md',
          'docs/holographic_bulk_original_modular_assignment_review_20261025.md',
          str(Path(__file__).resolve().relative_to(ROOT))]
BETA = 2*np.pi


def F(w, theta):
    if abs(w) < 1e-7:
        return -1+(BETA/2-theta)*w-(theta**2/2-BETA*theta/2+BETA**2/12)*w*w
    if w > 0:
        return -BETA*w*np.exp(-(BETA-theta)*w)/(-np.expm1(-BETA*w))
    return -BETA*w*np.exp(theta*w)/np.expm1(BETA*w)


def Fprime(w, theta):
    if abs(w) < 1e-7:
        return BETA/2-theta-(theta**2-BETA*theta+BETA**2/6)*w
    denominator = -np.expm1(-BETA*w)
    return F(w, theta)*(1/w+theta-BETA/denominator)


def functional(H, A, B, theta, d):
    h, U = eigh(H)
    a, b = U.conj().T@A@U, U.conj().T@B@U
    q = np.exp(d*h)[:, None]*(a*np.exp(-2*d*h)[None, :])@b
    q = q*np.exp(d*h)[None, :]/np.sqrt(2)
    factors = np.array([[F(x-y, theta) for y in h] for x in h])
    return U@(factors*q)@U.conj().T


def spectral(h, A, B, V, theta, d):
    out = np.zeros_like(A, dtype=complex)
    def E(i, j, k):
        return np.exp(d*(h[i]+h[j]-2*h[k]))
    for i in range(len(h)):
        for j in range(len(h)):
            for k in range(len(h)):
                for l in range(len(h)):
                    w = h[i]-h[j]
                    left = ((E(i,j,k)*F(w,theta)-E(l,j,k)*F(h[l]-h[j],theta))/(h[i]-h[l])
                            if h[i] != h[l] else E(i,j,k)*(d*F(w,theta)+Fprime(w,theta)))
                    middle = (F(w,theta)*(E(i,j,k)-E(i,j,l))/(h[k]-h[l])
                              if h[k] != h[l] else -2*d*E(i,j,k)*F(w,theta))
                    right = ((E(i,l,k)*F(h[i]-h[l],theta)-E(i,j,k)*F(w,theta))/(h[l]-h[j])
                             if h[l] != h[j] else E(i,j,k)*(d*F(w,theta)-Fprime(w,theta)))
                    out[i,j] += V[i,l]*A[l,k]*B[k,j]*left
                    out[i,j] += A[i,k]*V[k,l]*B[l,j]*middle
                    out[i,j] += A[i,k]*B[k,l]*V[l,j]*right
    return out/np.sqrt(2)


def direct_integral(H, A, B, V, theta, d):
    def integrand(s):
        exps, derivatives = [], []
        for length in (d+1j*s, -2*d, d-1j*s):
            e, derivative = expm_frechet(length*H, length*V)
            exps.append(e); derivatives.append(derivative)
        x,y,z = exps
        dx,dy,dz = derivatives
        derivative = (dx@A@y@B@z+x@A@dy@B@z+x@A@y@B@dz)/np.sqrt(2)
        return derivative/(4*np.sinh((s+1j*theta)/2)**2)
    return quad_vec(integrand, -36, 36, epsabs=2e-10, epsrel=2e-10)


def checks():
    rng=np.random.default_rng(20261026)
    def hermitian(n):
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        return (z+z.conj().T)/(2*n)
    theta,d=1.4,.47
    errors={}
    for label,h in [('distinct',np.array([0.,.3,.7,1.2,2.1])),
                    ('degenerate',np.array([0.,.3,.3,1.2,2.1]))]:
        A,B,V=[hermitian(5) for _ in range(3)]
        H=np.diag(h); answer=spectral(h,A,B,V,theta,d)
        eps=1e-5
        finite=(functional(H+eps*V,A,B,theta,d)-functional(H-eps*V,A,B,theta,d))/(2*eps)
        errors[label+'_finite_difference']=float(np.linalg.norm(answer-finite)/max(1,np.linalg.norm(answer)))
        if label=='degenerate':
            integral,estimate=direct_integral(H,A,B,V,theta,d)
            errors['direct_modular_integral']=float(np.linalg.norm(answer-integral)/max(1,np.linalg.norm(answer)))
            errors['quadrature_error_estimate']=float(estimate)
    M=8.; h=np.array([0.,M,0.,0.])
    V=np.zeros((4,4)); A=V.copy(); B=V.copy()
    V[0,1]=V[1,0]=1; A[1,2]=A[2,1]=1; B[2,3]=B[3,2]=1
    computed=spectral(h,A,B,V,theta,d)[0,3]
    trunk=np.exp(d*M)*(1+F(M,theta))/(np.sqrt(2)*M)
    internal=-np.expm1(d*M)/(np.sqrt(2)*M)
    exact=(1+np.exp(d*M)*F(M,theta))/(np.sqrt(2)*M)
    errors['four_state_identity']=float(abs(computed-exact))
    errors['trunk_internal_cancellation']=float(abs(trunk+internal-exact))
    large=40.
    scaled_tail=1+np.exp(d*large)*F(large,theta)
    tests={
        'distinct_energies_Frechet_check':errors['distinct_finite_difference']<2e-8,
        'degenerate_energies_Frechet_check':errors['degenerate_finite_difference']<2e-8,
        'direct_oriented_modular_integral':errors['direct_modular_integral']<2e-8,
        'four_state_coefficient':errors['four_state_identity']<1e-12,
        'exponential_trunk_term_cancels':errors['trunk_internal_cancellation']<1e-12,
        'nonzero_inverse_energy_tail':bool(abs(scaled_tail-1)<1e-12),
        'adverse_internal_omission_changes_result':bool(abs(trunk-exact)>1),
    }
    return {'all_pass':all(tests.values()),'checks':tests,'errors':errors,
            'four_state':{'M':M,'trunk':trunk,'internal':internal,'assembled':exact,
                          'large_M':large,'sqrt2_M_times_assembled':scaled_tail},
            'scope':'Finite ordered matrix algebra only; no actual-source integral, continuum bound, physical cut, or entropy result.',
            'source_generation_runs':0,'full_goal_complete':False}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode',choices=['check','freeze','verify'])
    mode=parser.parse_args().mode
    if mode=='verify':
        report=json.loads(OUT.read_text())
        passed=report['all_pass'] and all(report['checks'].values()) and all(
            (ROOT/p).is_file() and sha(ROOT/p)==h for p,h in report['input_hashes'].items())
        print(json.dumps({'all_pass':passed,'checks':len(report['checks']),'inputs':len(report['input_hashes'])}))
        return 0 if passed else 1
    if mode=='freeze' and OUT.exists():
        raise SystemExit('Frozen report exists; refusing overwrite.')
    report=checks()
    report['created_utc']=datetime.now(timezone.utc).isoformat()
    if mode=='freeze':
        if not report['all_pass']:
            raise SystemExit('Checks failed; refusing freeze.')
        report['input_hashes']={p:sha(ROOT/p) for p in INPUTS}
        OUT.parent.mkdir(parents=True,exist_ok=True)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))
    return 0 if report['all_pass'] else 1


if __name__=='__main__':
    raise SystemExit(main())
