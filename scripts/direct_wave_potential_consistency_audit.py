"""Separate rounded physical inputs from stored factored-potential arithmetic."""
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from direct_wave_interval_refined_compare import verify


def calculate(c,construction,radii,dps):
    with mp.workdps(dps):
        a,e,l,rp,distance,rt = [mp.mpf(c[k]) for k in ('spin','energy','angular','rp','distance','rt')]
        q = [mp.mpf(v) for v in c['quotient']]
        b = l-a*e
        polynomial = [e*e-1,mp.mpf(2),a*a*(e*e-1)-l*l,2*b*b]
        rebuilt_root = mp.findroot(lambda r:mp.polyval(polynomial,r),(mp.mpf('3.54'),mp.mpf('3.55')))
        rebuilt_q = [polynomial[0],polynomial[1]+rebuilt_root*polynomial[0]]
        rebuilt_q.append(polynomial[2]+rebuilt_root*rebuilt_q[1])
        original = construction['high']['decimal']
        eu,lu = mp.mpf(original['energy']),mp.mpf(original['angular'])
        def physical(r):
            delta = r*r-2*r+a*a
            p = e*(r*r+a*a)-a*l
            return p*p-delta*(r*r+b*b)
        def effective(r):
            return r*(r-rp-distance)*mp.polyval(q,r)
        def rate(r,j,variant):
            delta = (r-rp)*(r-(2-rp)) if variant=='stored' else r*r-2*r+a*a
            p = e*(r*r+a*a)-a*l
            potential = effective(r) if variant in ('stored','potential_only') else physical(r)
            assert potential>0
            numerator = a*b+(r*r+a*a)*p/delta if j==0 else b+a*p/delta
            return -numerator/mp.sqrt(potential)
        start = mp.mpf(float(radii[0]))
        variants = {}
        for variant in ('physical','potential_only','stored'):
            variants[variant] = [[mp.nstr(mp.quad(lambda x:rate(x,j,variant),[start,mp.mpf(float(r))]),dps)
                                  for j in (0,1)] for r in radii]
        probes = []
        for radius in np.linspace(3.2,3.5,601):
            r = mp.mpf(float(radius))
            direct = physical(r)
            rebuilt = r*(r-rebuilt_root)*mp.polyval(rebuilt_q,r)
            probes.append((float(abs(effective(r)/direct-1)),float(abs(rebuilt/direct-1)),float(r)))
        worst = max(probes)
        return dict(increments=variants,physical_turning_root=mp.nstr(rebuilt_root,dps),
                    stored_turning_root_residual=mp.nstr(physical(rt),dps),
                    effective_turning_root=mp.nstr(rp+distance,dps),
                    effective_minus_physical_turning_root=mp.nstr(rp+distance-rebuilt_root,dps),
                    energy_rounding=mp.nstr(e-eu,dps),angular_rounding=mp.nstr(l-lu,dps),
                    max_stored_relative_potential_error=worst[0],worst_sample_radius=worst[2],
                    max_consistent_factorization_error=max(p[1] for p in probes))


def main():
    previous_path = Path('data/derived/direct-wave-exterior-phase-increment-v1/report.json')
    previous = verify(previous_path)
    assert previous['precision_gate_pass']
    cpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt.json')
    construction_path = cpath.parent/'construction.json'
    c,construction = [json.loads(p.read_text()) for p in (cpath,construction_path)]
    radii = [r['radius'] for r in previous['rows']]
    low,high = [calculate(c,construction,radii,dps) for dps in (60,90)]
    with mp.workdps(90):
        refinement = max(abs(mp.mpf(a)-mp.mpf(b)) for variant in high['increments']
                         for row1,row2 in zip(low['increments'][variant],high['increments'][variant])
                         for a,b in zip(row1,row2))
        precision_pass = refinement<mp.mpf('1e-45')
        refinement_text = mp.nstr(refinement,30)
    physical = np.array(high['increments']['physical'],float)
    stored = np.array(high['increments']['stored'],float)
    potential_only = np.array(high['increments']['potential_only'],float)
    prediction = stored-physical
    observed = np.array([r['local_increment_error'] for r in previous['rows']])
    residual = observed-prediction
    rows = [dict(radius=r,observed_local_error=o.tolist(),predicted_stored_error=p.tolist(),
                 unexplained_residual=v.tolist(),potential_only_shift=d.tolist())
            for r,o,p,v,d in zip(radii,observed,prediction,residual,potential_only-physical)]
    out = Path('data/derived/direct-wave-potential-consistency-v1')
    out.mkdir(exist_ok=False)
    paths = [Path(__file__),previous_path,cpath,construction_path,
             Path('scripts/direct_wave_input_precision.py'),Path('scripts/direct_wave_quadrature_track.py'),
             Path('scripts/direct_wave_interval_refined_compare.py')]
    report = dict(rows=rows,high_precision=high,precision_change=refinement_text,
                  precision_gate_pass=bool(precision_pass),
                  max_prediction_residual=np.max(abs(residual),axis=0).tolist(),
                  explanation_gate_pass=bool(np.max(abs(residual))<1e-12),
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Numerical consistency diagnosis for fixed rounded a,E,L; stored factored potential versus exact physical potential, same radii and increment origin. No new trajectory/source replacement, no absolute release-phase validation, no quantum-gravity finding.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k not in ('hashes','high_precision')}),flush=True)
    print(json.dumps({k:v for k,v in high.items() if k!='increments'}),flush=True)


if __name__ == '__main__':
    main()
