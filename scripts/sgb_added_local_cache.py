"""Reusable HP local operators for frozen added coverage, with expansion checks."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
from pathlib import Path

import mpmath as mp
import numpy as np

import sgb_rotating_refinement as assembly
from sgb_rotating_pilot import basis_jets, INPUT
from sgb_rotating_fit_diagnostics import COMPONENTS
from sgb_operator_precision_audit import mp_ricci
from sgb_spectral_precision_audit import spectral_jets
from sgb_source_precision_audit import source_at

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-added-local-cache-v1'
SOURCES = [ROOT/'data/derived'/folder for folder in ('sgb-coverage-layers-v1','sgb-axis-layers-v1')]
SPOTS = (0,35,107,108,150,215,260)


def build(args):
    point,reference,reference_target = args
    x,u = point
    rp = 1+np.sqrt(1-.85**2)
    with mp.workdps(100):
        a,r,uv,p = map(lambda z:mp.mpf(float(z)),(.85,rp/x,u,rp))
        bg = list(map(mp.mpf,assembly.BACKGROUND(a,r,uv)))
        mapping = np.asarray(assembly.MAPPING(a,r,uv),dtype=object)
        operator = mp.matrix(8,24)
        for k in range(24):
            step = mp.mpf('1e-45')
            ricci = mp_ricci([v+mp.j*step*mp.mpf(mapping[i,k]) for i,v in enumerate(bg)])
            for j,(b,c) in enumerate(COMPONENTS):
                operator[j,k] = mp.im(ricci[b,c])/step
        ells = sorted(assembly.COEFFICIENTS)
        scalar = np.array([assembly.COEFFICIENTS[ell] for ell in ells]).T
        source,_,_ = source_at(assembly.BACKGROUND,a,r,uv,spectral_jets(scalar,ells,p/r,uv,p))
        target = [source[i,j] for i,j in COMPONENTS]
        serialized = [[mp.nstr(operator[i,j],75) for j in range(24)] for i in range(8)]
        serialized_target = [mp.nstr(v,75) for v in target]
        restored = mp.matrix([[mp.mpf(v) for v in row] for row in serialized])
        restoration_error = max(abs(v-w) for v,w in zip(restored,operator))
        basis = basis_jets(x,u,26,30,rp)
        expanded = np.array((restored*mp.matrix(basis.tolist())).tolist(),dtype=float)
        rounded_target = np.array([float(mp.mpf(v)) for v in serialized_target])
        expansion_error = float(np.max(abs(expanded-reference)))
        target_error = float(np.max(abs(rounded_target-reference_target)))
        assert expansion_error < 1e-30
        assert target_error < 1e-30
    return serialized,serialized_target,dict(x=float(x),u=float(u),
        max_absolute_serialization_error=float(restoration_error),
        max_absolute_reference_expansion_difference=expansion_error,
        max_absolute_reference_target_difference=target_error,
        rounded_expansion_exact=bool(np.array_equal(expanded,reference)))


def hashes(paths):
    return {str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    for folder in SOURCES:
        report = json.loads((folder/'report.json').read_text())
        for relative,expected in report['hashes'].items():
            assert hashes([ROOT/relative])[relative] == expected
    caches = [np.load(folder/'extra-rows.npz') for folder in SOURCES]
    points = np.concatenate([c['points'] for c in caches])
    expanded = np.concatenate([c['hp'] for c in caches])
    targets = np.concatenate([c['hp_target'] for c in caches])
    assert len(points)==len(set(map(tuple,points)))==261
    work = list(zip(points,expanded,targets))
    if args.verify:
        report = json.loads((OUT/'report.json').read_text())
        for path,expected in report['hashes'].items():
            assert hashes([ROOT/path])[path]==expected
        saved = np.load(OUT/'local-operators.npz')
        assert np.array_equal(saved['points'],points)
        with ProcessPoolExecutor(max_workers=7,initializer=assembly.init_worker) as pool:
            results = list(pool.map(build,[work[i] for i in SPOTS]))
        for i,result in zip(SPOTS,results):
            assert np.array_equal(saved['operators'][i],np.array(result[0]))
            assert np.array_equal(saved['targets'][i],np.array(result[1]))
        print('All artifact hashes and seven independent local reassemblies passed.')
        return
    OUT.mkdir(parents=True,exist_ok=False)
    rows = []
    with ProcessPoolExecutor(max_workers=16,initializer=assembly.init_worker) as pool:
        for i,result in enumerate(pool.map(build,work),1):
            rows.append(result)
            if i%24==0 or i==len(work):
                print(f'Validated reusable operator {i}/{len(work)}',flush=True)
    path = OUT/'local-operators.npz'
    np.savez_compressed(path,points=points,operators=np.array([r[0] for r in rows]),
                        targets=np.array([r[1] for r in rows]))
    paths = [Path(__file__),path,INPUT]+[folder/name for folder in SOURCES for name in ('report.json','extra-rows.npz')]
    paths += [ROOT/'scripts'/name for name in ('sgb_rotating_refinement.py','sgb_rotating_pilot.py',
              'sgb_rotating_fit_diagnostics.py','sgb_operator_precision_audit.py','sgb_spectral_precision_audit.py',
              'sgb_source_precision_audit.py','sgb_kerr_source.py','sgb_linear_metric_operator.py')]
    report = dict(rows=[r[2] for r in rows],digits=100,serialized_digits=75,complex_step='1e-45',
                  components=[list(v) for v in COMPONENTS],spot_reassembly_indices=list(SPOTS),
                  hashes=hashes(paths),scope='All261 added coverage points; local 8x24 operator and source serialized at75 significant digits. Reconstructs frozen26/30 basis expansion against prior caches. No fit, no new grid, no qualification; old1728 rows remain double.')
    (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
