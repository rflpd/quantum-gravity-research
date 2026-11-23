"""Three frozen singular directions mapped to linear horizon-output responses."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing
from pathlib import Path

import mpmath as mp
import numpy as np
import sgb_physical_qr as qr
import sgb_physical_sensitivity as audit
import sgb_nonpolynomial_recovery as engine
import sgb_split_design_fit_v2 as recovery
import sgb_factored_fit_probes as physics
import sgb_native_horizon as native
from sgb_contracted_boundary import BoundaryProfiles
from sgb_stable_boundary_profiles import correction

ROOT = qr.ROOT
OUT = ROOT/'data/derived/sgb-physical-horizon-sensitivity-v1'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    assert __debug__
    manifest = qr.inputs()
    report_path, archive = audit.OUT/'report.json', audit.OUT/'vectors.npz'
    report = json.loads(report_path.read_text())
    assert report['passed'] and report['selected_pairs_resolved']
    assert qr.digest(archive) == report['array_sha256']
    assert report['input_manifest'] == manifest
    paths = {Path(__file__), report_path, archive, Path(engine.__file__), Path(recovery.__file__),
             Path(physics.__file__), Path(native.__file__)}
    for name, value in report['hashes'].items():
        assert qr.digest(ROOT/name) == value
        paths.add(ROOT/name)
    map_path = ROOT/'data/derived/sgb-refined-coordinate-map-v1/transform.npz'
    map_report_path = map_path.parent/'report.json'
    mapped = json.loads(map_report_path.read_text())
    assert mapped['rounded']['passed'] and mapped['extended']['passed']
    assert qr.digest(map_path) == mapped['array_sha256']
    for name,value in mapped['hashes'].items():
        assert qr.digest(ROOT/name) == value
        paths.add(ROOT/name)
    paths.update((map_path,map_report_path))
    for name in ('sgb_contracted_boundary','sgb_stable_boundary_profiles','sgb_factored_infinity','sgb_spectral_precision_audit'):
        paths.add(ROOT/'scripts'/f'{name}.py')
    with np.load(archive) as saved:
        right, columns = saved['right'], saved['columns']
        singular = saved['singular_values'][saved['indices']]
    assert right.shape == (1543,3)
    engine.STATES = {}
    tasks = []
    for index in range(3):
        recovery.MAP = map_path
        recovery.initialize(right[:,index], columns)
        engine.STATES[index] = recovery.TRANSFORM, recovery.ALPHAS
        tasks += [(index,start,min(start+16,1592)) for start in range(0,1592,16)]
    hashes = {str(path.relative_to(ROOT)):qr.digest(path) for path in sorted(paths)}
    rows = {i:[] for i in range(3)}
    with ProcessPoolExecutor(max_workers=32,mp_context=multiprocessing.get_context('fork')) as pool:
        for index, block in pool.map(engine.recover_block,tasks):
            rows[index].extend(block)
    outputs = {}
    for index, records in rows.items():
        assert [row['index'] for row in records] == list(range(1592))
        assert all(row['passed'] for row in records)
        parameters = [row['parameter'] for row in records]
        pairs = {}
        for digits in (100,120):
            with mp.workdps(digits):
                a,p,u = mp.mpf(float(.85)),mp.mpf(float(1+np.sqrt(1-.85**2))),mp.mpf(0)
                R = 1+mp.sqrt(1-a*a)
                field = physics.jets(parameters,26,30,p/R,u,p)
                profile = BoundaryProfiles(parameters,26,30,p,a,R)
                field = [v+w for v,w in zip(field,correction(profile.profiles(u),R,R))]
                null,kappa,omega = native.quantities(field,a,R,u)
                assert abs(null)<mp.mpf('1e-70')
                assert max(abs(kappa-profile.reference[1]),abs(omega-profile.reference[2]))<mp.mpf('1e-70')
                values = dict(c=mp.mpf(parameters[0]),kappa1=kappa,omega_fractional=omega,Omega1=a/(2*R)*omega)
                pairs[str(digits)] = dict(unit_solver_vector={k:mp.nstr(v,40) for k,v in values.items()},
                                          unit_weighted_rhs={k:mp.nstr(v/mp.mpf(float(singular[index])),40) for k,v in values.items()})
        assert pairs['100'] == pairs['120']
        outputs[str(index)] = dict(sigma=float(singular[index]),pairs=pairs,
                                   eighty_mismatches=sum(not row['eighty_equal'] for row in records),
                                   recovery=records)
    assert hashes == {name:qr.digest(ROOT/name) for name in hashes}
    assert qr.inputs() == manifest
    result = dict(passed=True,outputs=outputs,hashes=hashes,recovered_parameters=4776,workers=32,
                  scope='Three smallest frozen singular directions,70digit coefficient recovery and100/120digit40digit horizon response. Per-unit weighted-RHS gains are directional sensitivities, not actual error sizes or a full worst-case bound. c is not charge; no continuum homogeneous-mode claim.')
    path = OUT/'report.json'
    if args.verify:
        assert json.loads(path.read_text()) == result
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        with path.open('x') as stream:
            stream.write(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:{key:value for key,value in v.items() if key!='recovery'} for k,v in outputs.items()},indent=2),flush=True)


if __name__ == '__main__':
    main()
