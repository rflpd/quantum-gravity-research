"""Full-grid unchanged-target audit, with compressed inputs loaded once."""
import argparse
import json
from pathlib import Path
import mpmath as mp
import numpy as np
import sgb_combined_native_operators as combined
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = combined.ROOT
OUT = ROOT/'data/derived/sgb-target-horizon-compatibility-v2'
FIELD = ROOT/'data/derived/sgb-manufactured-field-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    field = json.loads(FIELD.read_text())
    metadata = json.loads((combined.OUT/'report.json').read_text())
    assert field['passed'] and metadata['passed']
    for report in (field,metadata):
        for name,value in report['hashes'].items():
            assert combined.digest(ROOT/name)==value
    path = combined.OUT/'operators.npz'
    assert combined.digest(path)==metadata['array_sha256']
    with np.load(path) as saved:
        points, operators, norms = saved['points'], saved['operators'], saved['norms']
    p0 = float(1+np.sqrt(1-.85**2))
    scale = combined.pilot.physics.frame_scale(points,4,p0)
    pairs, vectors = {}, {}
    for digits in (100,120):
        with mp.workdps(digits):
            a,p = mp.mpf(float(.85)),mp.mpf(p0)
            root = 1+mp.sqrt(1-a*a)
            cache = BoundaryProfiles(field['parameters'],26,30,p,a,root)
            profiles = {float(u):cache.profiles(mp.mpf(float(u))) for u in np.unique(points[:,1])}
            rows, values = [], []
            for i,(x,u) in enumerate(points):
                r = mp.mpf(float(p0/x))
                add = correction(profiles[float(u)],root,r)
                action = [mp.fsum(mp.mpf(v)*w for v,w in zip(row,add))*mp.mpf(float(s))
                          for row,s in zip(operators[i],scale[i])]
                weighted = [v/mp.mpf(float(w)) for v,w in zip(action,norms)]
                values.extend(action)
                rows.append(dict(index=i,jet_max=mp.nstr(max(abs(mp.mpf(v)) for v in add),40),
                                 action=[mp.nstr(v,40) for v in action],
                                 weighted_max=mp.nstr(max(abs(v) for v in weighted),40)))
            pairs[str(digits)] = dict(radius_difference=mp.nstr(p-root,40),rows=rows,
                                      max_jet=max(float(row['jet_max']) for row in rows),
                                      max_scaled_action=max(float(abs(v)) for v in values),
                                      max_weighted_action=max(float(row['weighted_max']) for row in rows))
            vectors[digits] = values
    with mp.workdps(120):
        error = max(abs(v-w)/(1+abs(w)) for v,w in zip(vectors[100],vectors[120]))
        passed = error<mp.mpf('1e-70')
    paths = [Path(__file__),FIELD,path,combined.OUT/'report.json']
    paths += [ROOT/'scripts'/f'{name}.py' for name in ('sgb_contracted_boundary','sgb_native_horizon',
        'sgb_stable_boundary_profiles','sgb_factored_infinity','sgb_spectral_precision_audit','sgb_rotating_decay_weights')]
    report = dict(pairs=pairs,precision_error=mp.nstr(error,40),passed=bool(passed),
                  gate='1e-70 scaled absolute precision agreement',
                  hashes={str(p.relative_to(ROOT)):combined.digest(p) for p in paths},
                  scope='Full2313training-grid action of the horizon correction applied to the original manufactured target. Source unchanged. Quantifies one corrected target, not an irreducible fit floor, exact map representability, continuum bound or physical result.')
    if not args.verify:
        OUT.mkdir(parents=True,exist_ok=False)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    else:
        assert json.loads((OUT/'report.json').read_text())==report
    print(json.dumps(dict(passed=report['passed'],precision_error=report['precision_error'],
                         summary={k:v for k,v in pairs['120'].items() if k!='rows'}),indent=2),flush=True)
    assert report['passed']


if __name__=='__main__':
    main()
