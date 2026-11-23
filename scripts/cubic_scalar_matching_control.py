#!/usr/bin/env python3
"""Cross-contour cubic response and explicit matching to the retained scalar action."""

from fractions import Fraction
import json
from pathlib import Path

import numpy as np

import cubic_axial_response_control as cubic
import quartic_gr_global_control as gr
from geometry_bridge_benchmark import ROOT,digest

TABLE=ROOT/'data/raw/physics-bridge-references/beyond-kerr-subset-v1/QNM_shifts/cubic_even_domega_minus_l2_m2_n0.txt'
TABLE_HASH='2c3f8cd734e538ab18522a7aa462a44148c3f910c3a07a2430cfac4211ce8ef0'
MATCHING=ROOT/'data/index/heavy_curvature_matching_v1.json'
MATCHING_HASH='6c399d904efa2fb3519ef8dc15ed2578505ceacac266206bcecd6b967479219d'


def normalization():
    if digest(MATCHING.read_bytes())!=MATCHING_HASH:
        raise ValueError('Scalar matching extraction changed')
    matching=json.loads(MATCHING.read_text())
    for name,expected in matching['source_sha256'].items():
        if digest((ROOT/'data/raw/physics-bridge-references/heavy-curvature-v1'/name).read_bytes())!=expected:
            raise ValueError(f'Scalar primary source changed: {name}')
    scalar=matching['species']['real_scalar']
    # lambda=2*d9/(m_heavy^2*Mpl^2), epsilon=1/(m_heavy^2*Mpl^2*rg^4).
    alpha_per_epsilon_d9=2*Fraction(2)**4
    c1_pi2=(Fraction(scalar['matyjasek_alpha9'])+Fraction(scalar['matyjasek_alpha10'])/2)/192
    lambda_times_pi_m2_over_G=16*c1_pi2
    return {'alpha_per_epsilon_d9':str(alpha_per_epsilon_d9),
            'matching_index_sha256':MATCHING_HASH,
            'matching_source_sha256':matching['source_sha256'],
            'real_scalar_c1_times_pi2':str(c1_pi2),
            'lambda_times_pi_m2_over_G':str(lambda_times_pi_m2_over_G),
            'passed':alpha_per_epsilon_d9==32 and c1_pi2==Fraction(1,483840)
                     and lambda_times_pi_m2_over_G==Fraction(1,30240)
                     and c1_pi2==Fraction(scalar['goon_c1_times_16pi2'])/16}


def published_row():
    if digest(TABLE.read_bytes())!=TABLE_HASH:
        raise ValueError('Pinned independent response table changed')
    receipt=json.loads(TABLE.with_suffix(TABLE.suffix+'.receipt.json').read_text())
    if receipt['sha256']!=TABLE_HASH or receipt['bytes']!=TABLE.stat().st_size:
        raise ValueError('Response receipt mismatch')
    rows=np.loadtxt(TABLE)
    zero=rows[rows[:,0]==0]
    if len(zero)!=1:
        raise ValueError('Expected one zero-spin row')
    return complex(zero[0,1],zero[0,2]),receipt


def calculate():
    reference,receipt=published_row()
    match=normalization()
    old_path=ROOT/'data/derived/cubic-axial-response-control-v1/report.json'
    old=json.loads(old_path.read_text())
    if old['script_sha256']!=digest((ROOT/'scripts/cubic_axial_response_control.py').read_bytes()):
        raise ValueError('Replay upstream cubic pilot after code changes')
    for name,expected in old['dependencies'].items():
        if digest((ROOT/'scripts'/name).read_bytes())!=expected:
            raise ValueError(f'Upstream dependency changed: {name}')
    settings=[dict(match=4.,epsilon=.003,length=40.,angle=.9,order=16,rtol=1e-11),
              dict(match=3.5,epsilon=.003,length=80.,angle=.6,order=18,rtol=1e-11)]
    rows=[]
    for variant,base in enumerate(settings):
        for direction,step in (('d9',1e-5),('d9',3e-6),('d58',3e-6)):
            roots=[gr.solve_case({**base,'direction':direction,'coupling':sign*step},cubic.mismatch) for sign in (-1,1)]
            value=(complex(*roots[1]['omega'])-complex(*roots[0]['omega']))/(2*step)
            row={'variant':variant,'direction':direction,'step':step,'roots':roots,
                 'source_derivative':[value.real,value.imag],
                 'canonical_derivative':[value.real/32,value.imag/32] if direction=='d9' else None,
                 'published_absolute_difference':abs(value/32-reference) if direction=='d9' else None}
            rows.append(row)
            print(json.dumps({k:v for k,v in row.items() if k!='roots'}),flush=True)
    old_values=[complex(*r['derivative'])/32 for r in old['rows'] if r['direction']=='d9']
    new_values=[complex(*r['canonical_derivative']) for r in rows if r['direction']=='d9']
    values=old_values+new_values
    spread=max(abs(a-b) for a in values for b in values)
    published_error=max(abs(v-reference) for v in values)
    null=max(abs(complex(*r['source_derivative'])) for r in rows if r['direction']=='d58')
    passed=match['passed'] and old['all_numerical_checks_pass'] and spread<1e-6 and published_error<1e-6 and null<1e-4 and all(
        root['root_success'] and root['matching_residual']<1e-7 for row in rows for root in row['roots'])
    return {'status':'LEADING_LOCAL_SCALAR_CUBIC_RESPONSE_CROSSCHECK_NOT_DISCOVERY',
            'normalization':match,'published_reference':[reference.real,reference.imag],
            'published_reference_url':receipt['url'],'published_table_sha256':TABLE_HASH,
            'upstream_report_sha256':digest(old_path.read_bytes()),
            'script_sha256':digest(Path(__file__).read_bytes()),
            'rows':rows,'canonical_derivative_spread':spread,'published_error_max':published_error,'null_derivative_max':null,
            'thresholds':{'canonical_spread':1e-6,'published_difference':1e-6,'null':1e-4,'root_residual':1e-7},
            'all_checks_pass':passed,
            'conditional_local_prediction':'delta(M_BH*omega) = K * G/(30240*pi*m_scalar^2*M_BH^4), K approximately 0.2460611-0.1321339i',
            'full_finite_mass_prediction':None,'new_physics_claim':False,
            'limitations':['Leading local one-real-scalar cubic term, assuming no other Wilson coefficients.',
                           'Heavy-mass, weak-curvature and perturbative-loop domain required.',
                           'Agreement with published numerical data is not independent experimental evidence.',
                           'No full m^-4 matching, nonlocal/state-dependent response, or observability claim.']}


if __name__=='__main__':
    result=calculate()
    output=ROOT/'data/derived/cubic-scalar-matching-control-v1/report.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(output.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass'],
                      'spread':result['canonical_derivative_spread'],'reference_error':result['published_error_max']}))
    if not result['all_checks_pass']:
        raise AssertionError('Scalar matching checks failed; result retained')
