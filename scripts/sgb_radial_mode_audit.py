"""Retained replay versus refinement differences and radial-mode attribution."""
import argparse
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

from sgb_spectral_precision_audit import spectral_jets, polynomial_jets
from sgb_nullness_profile import horizon_defect, correction_jets
from sgb_kappa_profile import slope_defect, slope_jets
from sgb_omega_profile import omega_profiles, omega_jets
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/'data/derived/sgb-coefficient-radial-sequence-v1'
OUT = ROOT/'data/derived/sgb-radial-mode-audit-v1/report.json'
POINTS = [(x,u) for x in ('.071','.283','.571','.813','.987','.9991') for u in ('.217','.887')]


def correction(coeff, x, u, rp, a, root):
    d = horizon_defect(coeff,30,a,root,rp,u)
    s = slope_defect(coeff,30,a,root,rp,u)
    o = omega_profiles(coeff,30,a,root,rp,u)
    r = rp/x
    value = [v+w for v,w in zip(correction_jets(d,root,r),slope_jets(s,root,r))]+[mp.mpf(0)]*18
    return [v+w for v,w in zip(value,omega_jets(o,root,r))]


def modes(coeff,x,u,rp):
    radial = polynomial_jets(2*x-1,coeff.shape[1]-1,'chebyshev')
    angular = polynomial_jets(u,30,'legendre')
    fields = []
    for field in coeff:
        terms = []
        for i,row in enumerate(field):
            angles = [mp.fsum(mp.mpf(float(c))*angular[ell][d] for c,ell in zip(row,range(0,31,2))) for d in range(3)]
            v,dx,ddx = radial[i]
            terms.append([v*angles[0],-2*x*x/rp*dx*angles[0],v*angles[1],
                          (4*x**4*ddx+4*x**3*dx)/rp**2*angles[0],
                          -2*x*x/rp*dx*angles[1],v*angles[2]])
        fields.append(terms)
    return fields


def compute():
    paths = [BASE/'report.json',BASE/'replay-degree-22.json']
    fits = json.loads(paths[0].read_text())['rows']
    replay = json.loads(paths[1].read_text())
    assert replay['passed'] is False
    fits = fits+[replay['observed']['rows'][0]]
    coefficients = [np.array(f['coefficients']).reshape(4,f['n']+1,16) for f in fits]
    with mp.workdps(90):
        a = mp.mpf(float(.85))
        rp = mp.mpf(float(1+np.sqrt(1-.85**2)))
        root = 1+mp.sqrt(1-a*a)
        values, corrections = [], []
        for coeff in coefficients:
            jets, profiles = [], []
            for xs,us in POINTS:
                x,u = mp.mpf(xs),mp.mpf(us)
                raw = [v for field in coeff for v in spectral_jets(field,range(0,31,2),x,u,rp)]
                profile = correction(coeff,x,u,rp,a,root)
                jets.append([v+w for v,w in zip(raw,profile)])
                profiles.append(profile)
            values.append(jets)
            corrections.append(profiles)
        pairs = []
        for first,second,label in ((0,3,'22-original-to-replay'),(0,1,'22-to-26'),(1,2,'26-to-30')):
            maxima = [max(abs(values[second][p][6*f+j]-values[first][p][6*f+j]) for p in range(12) for f in range(4)) for j in range(6)]
            pairs.append(dict(pair=label,max_value_r_u_rr_ru_uu=list(map(float,maxima))))
        ratios = [[pairs[0]['max_value_r_u_rr_ru_uu'][j]/pair['max_value_r_u_rr_ru_uu'][j] for j in range(6)] for pair in pairs[1:]]
        decomposition, checks = [], []
        x,u = mp.mpf('.9991'),mp.mpf('.887')
        expansions = [modes(c,x,u,rp) for c in coefficients[:3]]
        for index,coeff in enumerate(coefficients[:3]):
            for field in range(4):
                expected = spectral_jets(coeff[field],range(0,31,2),x,u,rp)
                checks += [abs(mp.fsum(row[j] for row in expansions[index][field])-expected[j]) for j in range(6)]
        for first,second in ((0,1),(1,2)):
            n = fits[first]['n']
            for field in range(4):
                for j in (3,4,5):
                    left,right = expansions[first][field],expansions[second][field]
                    contributions = [right[k][j]-(left[k][j] if k<=n else 0) for k in range(len(right))]
                    shared,added = mp.fsum(contributions[:n+1]),mp.fsum(contributions[n+1:])
                    profile = corrections[second][-1][6*field+j]-corrections[first][-1][6*field+j]
                    total = values[second][-1][6*field+j]-values[first][-1][6*field+j]
                    checks.append(abs(shared+added+profile-total))
                    decomposition.append(dict(pair=f'{fits[first]["n"]}-to-{fits[second]["n"]}',field=field,
                                              derivative=('value','r','u','rr','ru','uu')[j],
                                              shared_modes=float(shared),added_modes=float(added),
                                              boundary_correction=float(profile),total=float(total),
                                              radial_contributions=list(map(float,contributions))))
        assert max(checks)<mp.mpf('1e-70')
    paths += [Path(__file__)]+[ROOT/'scripts'/p for p in ('sgb_spectral_precision_audit.py','sgb_nullness_profile.py','sgb_kappa_profile.py','sgb_omega_profile.py','sgb_rotating_clustered.py')]
    return dict(pairs=pairs,replay_to_refinement_max_ratios=ratios,decomposition=decomposition,
                decomposition_point=['.9991','.887'],max_reconstruction_error=float(max(checks)),
                scope='90-digit evaluation of fixed binary64 coefficients; finite probes. Single retained replay pair is not a universal numerical error bound. Radial-mode attribution is algebraic, not causal evidence or a license to filter modes.',
                hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report = compute()
    if args.verify:
        compare(json.loads(OUT.read_text()),report)
        print('Radial mode audit replay passed')
    else:
        OUT.parent.mkdir(parents=True,exist_ok=False)
        OUT.write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({k:report[k] for k in ('pairs','replay_to_refinement_max_ratios','max_reconstruction_error')},indent=2))


if __name__ == '__main__':
    main()
