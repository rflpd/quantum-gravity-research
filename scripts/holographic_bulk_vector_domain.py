#!/usr/bin/env python3
"""Exact covector, Proca Gram, and equal-time contact checks."""

import argparse
from functools import lru_cache
import importlib.util
import json

import sympy as sp

from entropy_remainder_bounds import ROOT, sha
from holographic_report_replay import verify

OUT=ROOT/'data/derived/holographic-bulk-vector-domain-v2/report.json'
LEGACY=ROOT/'data/derived/holographic-bulk-vector-domain-v1'


@lru_cache(maxsize=1)
def algebra():
    t,x,z=sp.symbols('t x z',real=True,positive=True)
    k,lam,other,omega,omegap=sp.symbols('k lambda lambda_prime omega omega_prime',real=True)
    coords=(t,x,z)
    metric=sp.diag(-1,1,1)/z**2
    inverse=metric.inv()
    gamma=[[[sp.simplify(sum(inverse[a,d]*(sp.diff(metric[d,c],coords[b])+
        sp.diff(metric[d,b],coords[c])-sp.diff(metric[b,c],coords[d]))/2 for d in range(3)))
        for c in range(3)] for b in range(3)] for a in range(3)]
    f,g=sp.Function('f')(z),sp.Function('g')(z)
    families=[sp.Matrix([k*f/lam,-omega*f/lam,0]),
        sp.Matrix([z*omega*sp.diff(f,z)/lam,-z*k*sp.diff(f,z)/lam,-sp.I*z*lam*f]),
        sp.Matrix([-sp.I*omega*z*g,sp.I*k*z*g,sp.diff(z*g,z)])]

    def derivative(value,a):
        return (-sp.I*omega*value if a==0 else sp.I*k*value if a==1 else sp.diff(value,z))

    def reduce(value,func,nu_squared):
        second=-sp.diff(func,z)/z-(lam*lam-nu_squared/z**2)*func
        third=sp.diff(second,z).subs(sp.diff(func,z,2),second)
        value=value.subs(sp.diff(func,z,3),third).subs(sp.diff(func,z,2),second)
        dispersion=sp.Poly(omega**2-k*k-lam*lam,omega,domain='EX')
        remainder=sp.Poly(sp.expand(value),omega,domain='EX').rem(dispersion).as_expr()
        return sp.simplify(remainder)

    residuals,divergences,strengths=[],[],[]
    for index,b in enumerate(families):
        func,nu_squared=(f,4) if index<2 else (g,5)
        nabla=[[derivative(b[c],a)-sum(gamma[e][a][c]*b[e] for e in range(3))
                 for c in range(3)] for a in range(3)]
        lap=[]
        for c in range(3):
            lap.append(sum(inverse[a,a]*(derivative(nabla[a][c],a)
                -sum(gamma[e][a][a]*nabla[e][c]+gamma[e][a][c]*nabla[a][e]
                     for e in range(3))) for a in range(3)))
        residuals.append([str(reduce(-lap[c]+2*b[c],func,nu_squared)) for c in range(3)])
        div=sum(inverse[a,a]*nabla[a][a] for a in range(3))
        divergences.append(str(reduce(div-(4*z*g if index==2 else 0),func,nu_squared)))
        if index<2:
            strengths.append([reduce(derivative(b[c],0)-derivative(b[0],c),f,4) for c in (1,2)])
    targets=[[sp.I*lam*f,-k*sp.diff(f,z)/lam],[0,-4*omega*f/(lam*z)]]
    field_residuals=[str(sp.simplify(actual-expected)) for pair,target in zip(strengths,targets)
                     for actual,expected in zip(pair,target)]

    # Keep different radial parameters before using distributional orthogonality.
    fp=sp.Function('fp')(z)
    prime=lambda v:v.subs({lam:other,omega:omegap,f:fp},simultaneous=True)
    conjugate=lambda v:sp.conjugate(v).replace(sp.conjugate(f),f).replace(
        sp.conjugate(sp.diff(f,z)),sp.diff(f,z))
    product=lambda a,b:sp.expand(sp.I*z*sum(conjugate(families[a][c])*prime(strengths[b][c-1])
        -conjugate(strengths[a][c-1])*prime(families[b][c]) for c in (1,2)))
    common=z*(omega*other/lam+omegap*lam/other)*f*fp
    cross=z*z*k*(lam/other*f*sp.diff(fp,z)+other/lam*sp.diff(f,z)*fp)
    gram=[str(sp.simplify(product(0,0)-common)),str(sp.simplify(product(1,1)-4*common)),
          str(sp.simplify(product(0,1)-cross))]
    radial=lambda v:-sp.diff(v,z,2)-sp.diff(v,z)/z+4*v/z**2
    commutator=sp.simplify(radial(z*sp.diff(f,z))-z*sp.diff(radial(f),z)-2*radial(f))
    n,i=sp.symbols('N I')
    mixed=k/(lam*other)*((lam*lam-other*other)*i-2*other*other*n)
    mixed=sp.simplify(mixed.subs(i,2*other*other*n/(lam*lam-other*other)))
    zx,zy=sp.symbols('z_X z_Y',positive=True)
    delta=sp.DiracDelta(zx-zy)
    contact=sp.simplify(-zx*(sp.diff(delta,zx)+sp.diff(delta,zy))/4)
    return dict(mode_residuals=residuals,divergence_residuals=divergences,
        field_strength_residuals=field_residuals,gram_integrand_residuals=gram,
        radial_commutator=str(commutator),mixed_gram=str(mixed),equal_time_tz_contact=str(contact))


def make_report():
    result=algebra()
    gates=dict(covector_modes=all(row==['0']*3 for row in result['mode_residuals']),
        divergences=result['divergence_residuals']==['0']*3,
        field_strengths=result['field_strength_residuals']==['0']*4,
        gram_integrands=result['gram_integrand_residuals']==['0']*3,
        radial_commutator=result['radial_commutator']=='0',
        mixed_gram=result['mixed_gram']=='0',equal_time_contact=result['equal_time_tz_contact']=='0')
    paths=['scripts/holographic_bulk_vector_domain.py','tests/test_holographic_bulk_vector_domain.py',
        'docs/holographic_bulk_vector_domain_protocol_20261004.md',
        'docs/holographic_bulk_full_window_review_20261004.md',
        'docs/holographic_bulk_full_window_source_derivation_20261004.md',
        'scripts/holographic_report_replay.py',
        'data/derived/holographic-bulk-vector-domain-v1/report.json',
        'data/derived/holographic-bulk-vector-domain-v1/source_snapshot.py',
        'data/derived/holographic-bulk-vector-domain-v1/test_snapshot.py']
    return dict(schema='holographic-bulk-vector-domain-v2',algebra=result,gates=gates,
        all_gates_pass=all(gates.values()),provenance={p:sha(ROOT/p) for p in paths},
        scope=dict(exact_local_operator_and_normalization_algebra=True,
            functional_completeness_proof_in_review=True,automated_full_functional_proof=False,
            actual_finite_face_qualified=False,physical_graviton_kernel_identified=False,
            prepared_pairing=False,full_goal_complete=False))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--verify',action='store_true')
    parser.add_argument('--verify-v1',action='store_true')
    args=parser.parse_args()
    if args.verify_v1:
        spec=importlib.util.spec_from_file_location('vector_domain_v1',LEGACY/'source_snapshot.py')
        legacy=importlib.util.module_from_spec(spec)
        spec.loader.exec_module(legacy)
        archived={ROOT/'scripts/holographic_bulk_vector_domain.py':LEGACY/'source_snapshot.py',
                  ROOT/'tests/test_holographic_bulk_vector_domain.py':LEGACY/'test_snapshot.py'}
        legacy.sha=lambda path:sha(archived.get(path,path))
        report=legacy.make_report()
        verify(json.loads((LEGACY/'report.json').read_text()),report)
        print('Full v1 development replay passed using archived source/test hashes')
        if not report['all_gates_pass']:
            raise SystemExit('Preserved v1 symbolic-reduction defect; not a physics failure')
        return
    report=make_report()
    payload=json.dumps(report,indent=2,sort_keys=True)+'\n'
    verify(report,json.loads(payload))
    if args.verify:
        verify(json.loads(OUT.read_text()),report)
        print('Full vector domain algebra replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(payload)
    print(json.dumps(report['gates'],indent=2))
    if not report['all_gates_pass']:
        raise SystemExit('Gates failed; report preserved')


if __name__=='__main__':
    main()
