"""Freeze captured solve; separate emitted-design and parameter-recovery errors."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT/'data/derived/sgb-refined-solve-capture-v1'
OUT = ROOT/'data/derived/sgb-refined-contraction-audit-v1'


def compute():
    source = json.loads((SOURCE/'report.json').read_text())
    path = SOURCE/'intermediates.npz'
    assert hashlib.sha256(path.read_bytes()).hexdigest()==source['array_sha256']
    saved = np.load(path)
    wide = np.longdouble
    # Freeze the binary64 division used by the original parameter recovery.
    alpha = (saved['solution']/saved['columns']).astype(wide)
    T = saved['transform'].astype(wide)
    recovered = T@alpha
    original = saved['parameters'].astype(wide)
    assert np.array_equal(saved['transform']@(saved['solution']/saved['columns']),saved['parameters'])
    rows,arrays = [],{}
    peak = lambda v:float(np.max(abs(v)))
    for i,index in enumerate(saved['selected']):
        O = saved['expanded'][i].astype(wide)
        scale = saved['scale'][i].astype(wide)
        target = saved['target'][i].astype(wide)
        A,y = saved['solver_matrix'][i].astype(wide),saved['solver_rhs'][i].astype(wide)
        emitted = (A@saved['solution'].astype(wide)-y)*saved['norms'].astype(wide)
        assembled = ((O@T)@alpha-target)*scale
        recovered_residual = (O@recovered-target)*scale
        original_residual = (O@original-target)*scale
        assembly_delta = assembled-emitted
        association_delta = recovered_residual-assembled
        recovery_delta = original_residual-recovered_residual
        closure = original_residual-emitted-assembly_delta-association_delta-recovery_delta
        assert peak(closure)<1e-15
        rows.append(dict(index=int(index),point=saved['points'][i].tolist(),emitted_max=peak(emitted),
                         reassembled_max=peak(assembled),recovered_max=peak(recovered_residual),original_max=peak(original_residual),
                         assembly_delta=peak(assembly_delta),association_delta=peak(association_delta),recovery_delta=peak(recovery_delta),closure=peak(closure)))
        arrays[str(index)] = np.array([emitted,assembled,recovered_residual,original_residual,assembly_delta,association_delta,recovery_delta],dtype=wide)
    O = saved['holdout_expanded'].astype(wide)
    scale = saved['holdout_scale'].astype(wide)
    target = saved['holdout_target'].astype(wide)
    old,new = (O@original-target)*scale,(O@recovered-target)*scale
    arrays['holdouts'] = np.array([old,new,new-old],dtype=wide)
    paths = [Path(__file__),SOURCE/'report.json',path,ROOT/'scripts/sgb_rotating_clustered.py']
    return dict(rows=rows,replay_passed=source['replay_passed'],parameter_recovery_delta=peak(original-recovered),
                holdouts=[dict(index=i,point=saved['holdout_points'][i].tolist(),original_max=peak(old[i]),recovered_max=peak(new[i]),delta=peak(new[i]-old[i])) for i in range(len(old))],
                longdouble_mantissa_bits=int(np.finfo(wide).nmant),hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                scope='Frozen binary64 basis-expanded operators, map, solution and alpha division. Extended contraction only. Assembly delta includes emitted matrix scaling/rounding; no new operator precision or solve. Signed component maxima do not add.'),arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report,arrays = compute()
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        saved = np.load(OUT/'vectors.npz')
        assert all(np.array_equal(value,saved[key]) for key,value in arrays.items())
        print('Contraction audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'vectors.npz',**arrays)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(dict(parameter_recovery_delta=report['parameter_recovery_delta'],
                          training_maxima={key:max(r[key] for r in report['rows']) for key in ('emitted_max','original_max','assembly_delta','association_delta','recovery_delta')},
                          holdout_original=max(r['original_max'] for r in report['holdouts']),holdout_recovered=max(r['recovered_max'] for r in report['holdouts']),
                          holdout_recovery_delta=max(r['delta'] for r in report['holdouts'])),indent=2))


if __name__=='__main__':
    main()
