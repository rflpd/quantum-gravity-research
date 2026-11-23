#!/usr/bin/env python3
"""Combine checked local one-loop scalar cubic/quartic axial responses."""

from fractions import Fraction
import itertools
import json
import math
from pathlib import Path

from geometry_bridge_benchmark import ROOT,digest

INPUTS={
    'cubic':('data/derived/cubic-scalar-matching-control-v1/report.json','a8a7f44468d68c7e183ab31d8eae9752d76ed024e37f22033021a990f26a5bbf'),
    'quartic1':('data/derived/quartic-horizon-refinement-v1/report.json','184ed7fe41653287189c0acbabadec7b347410589322eb54474812d38441c3f5'),
    'quartic2':('data/derived/quartic-dual-response-control-v1/report.json','42b3a9d377fcd104d37c83d5fb8c60afdff368dfe2703a1cb8057479c255e59d'),
    'matching':('data/derived/quartic-matching-v1/matching_20260918T182930501969Z.json','d2c10d7904302f5da75f02478f422ea5a1025608a022de24d30185ba03138e95'),
}


def load_inputs():
    results={}
    for name,(path,expected) in INPUTS.items():
        raw=(ROOT/path).read_bytes()
        if digest(raw)!=expected:
            raise ValueError(f'Frozen input changed: {name}')
        result=json.loads(raw)
        if not result['all_checks_pass']:
            raise ValueError(f'Upstream calculation did not pass: {name}')
        results[name]=result
    return results


def coefficients(data):
    cubic=Fraction(data['cubic']['normalization']['lambda_times_pi_m2_over_G'])
    action=[Fraction(v) for v in data['matching']['action_coefficients_times_pi2_m4']]
    canonical=[16*v for v in action]
    if cubic!=Fraction(1,30240) or canonical!=[Fraction(11,604800),Fraction(1,604800)]:
        raise ValueError('Unexpected scalar coefficient convention')
    return cubic,canonical


def contributions(k3,k1,k2,u):
    if not math.isfinite(u) or u<10:
        raise ValueError('Declared heavy-mass screen requires finite m*M>=10')
    leading=k3/(30240*math.pi*u**2)
    next_order=(11*k1+k2)/(604800*math.pi*u**4)
    return leading,next_order


def interval(values):
    return [min(values),max(values)]


def calculate():
    data=load_inputs()
    cubic,quartic=coefficients(data)
    k3=[complex(*row['canonical_derivative']) for row in data['cubic']['rows'] if row['direction']=='d9']
    k1=[-complex(*row['derivative']) for row in data['quartic1']['rows']]
    k2=[complex(*row['canonical_response']) for row in data['quartic2']['rows']]
    combinations=list(itertools.product(k3,k1,k2))
    rows=[]
    for u in (10.,30.,100.):
        terms=[contributions(*values,u) for values in combinations]
        rows.append({'m_scalar_times_M_BH':u,'combinations':len(terms),
                     'leading_per_G_over_M2_real_range':interval([a.real for a,b in terms]),
                     'leading_per_G_over_M2_imag_range':interval([a.imag for a,b in terms]),
                     'quartic_per_G_over_M2_real_range':interval([b.real for a,b in terms]),
                     'quartic_per_G_over_M2_imag_range':interval([b.imag for a,b in terms]),
                     'quartic_to_cubic_magnitude_range':interval([abs(b)/abs(a) for a,b in terms]),
                     'quartic_to_cubic_signed_real_range':interval([b.real/a.real for a,b in terms]),
                     'quartic_to_cubic_signed_imag_range':interval([b.imag/a.imag for a,b in terms]),
                     'local_sum_per_G_over_M2_real_range':interval([(a+b).real for a,b in terms]),
                     'local_sum_per_G_over_M2_imag_range':interval([(a+b).imag for a,b in terms])})
    passed=all(row['quartic_to_cubic_magnitude_range'][1]<.003
               and row['quartic_to_cubic_signed_real_range'][1]<0
               and row['quartic_to_cubic_signed_imag_range'][0]>0 for row in rows)
    return {'status':'RESTRICTED_LOCAL_SCALAR_QNM_ORDERS_COMBINED_NOT_NEW_PHYSICS',
            'inputs':{name:{'path':path,'sha256':sha} for name,(path,sha) in INPUTS.items()},
            'script_sha256':digest(Path(__file__).read_bytes()),
            'action_coefficients':{'cubic_times_pi_m2_over_G':str(cubic),'quartic_times_pi_m4_over_G':[str(v) for v in quartic]},
            'mode':'Schwarzschild ell=2 axial fundamental, M_BH*omega',
            'formula':'deltaOmega = [G/M_BH^2]/(30240*pi*u^2) * [K3+(11*K1+K2)/(20*u^2)], u=m_scalar*M_BH',
            'rows':rows,'all_checks_pass':passed,'new_physics_claim':False,
            'full_finite_mass_prediction':None,'observability_assessed':False,
            'conditions':['One minimally coupled real scalar; only its loop-induced local Wilson coefficients.',
                          'Linear order in induced couplings; cubic-squared terms excluded by loop order.',
                          'Complete matched on-shell vacuum basis and admissible field redefinitions from cited literature.',
                          'm*M>=10 is the chosen screen, not a proof of every EFT condition; require weak curvature and loop perturbativity separately.'],
            'limitations':['Ranges span correlated numerical variants, not confidence intervals or certified errors.',
                           'Comparing the first two nonzero orders does not bound the uncomputed remainder.',
                           'No specific G/M^2, particle mass, black-hole mass or detector sensitivity assigned.',
                           'State-dependent/nonlocal effects, graviton loops and additional UV coefficients excluded.',
                           'This verifies and combines known physics; it does not discover a quantum-gravity theory.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/scalar-local-order-comparison-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass'],'u10':result['rows'][0]}))
    if not result['all_checks_pass']:
        raise AssertionError('Order comparison checks failed; report retained')
