"""Decompose rejected-map errors on prescribed worst columns and controls."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.linalg import null_space,qr,solve_triangular
from scipy.sparse import csr_matrix
from sgb_factored_map import constraints
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-precondition-stage-audit-v1'


def compute():
    M,B = constraints(.85,26,30)
    Z = null_space(B,rcond=1e-11)
    Q,R = qr(M@Z,mode='economic')
    T = solve_triangular(R.T,Z.T,lower=True).T
    map_errors = np.max(abs(M@T-Q),axis=0)
    boundary_errors = np.max(abs(B@T),axis=0)
    selected = sorted(set(np.argsort(map_errors)[-3:].tolist()+np.argsort(boundary_errors)[-3:].tolist()+[0,Z.shape[1]//2,Z.shape[1]-1]))
    wide = np.longdouble
    Mw = csr_matrix(M.astype(wide))
    Bw,Zw,Qw,Rw = [np.asarray(v,dtype=wide) for v in (B,Z,Q,R)]
    MZw = Mw@Zw
    rows,arrays = [],{}
    peak = lambda v:float(np.max(abs(v)))
    for index in selected:
        e = np.zeros(R.shape[0],dtype=wide)
        e[index] = 1
        v = solve_triangular(R,np.asarray(e,dtype=float)).astype(wide)
        before = peak(Rw@v-e)
        for _ in range(3):
            residual = e-Rw@v
            v += solve_triangular(R,np.asarray(residual,dtype=float)).astype(wide)
        combined = Zw@v
        original = T[:,index].astype(wide)
        combination = Mw@(original-combined)
        factorization = MZw@v-Qw@(Rw@v)
        triangular = Qw@(Rw@v-e)
        total = Mw@original-Qw[:,index]
        closure = total-combination-factorization-triangular
        # Signed vectors telescope; component maxima do not add.
        assert peak(closure)<1e-10
        rows.append(dict(column=index,original_map=peak(total),refined_map=peak(Mw@combined-Qw[:,index]),
                         combination_component=peak(combination),factorization_component=peak(factorization),triangular_component=peak(triangular),closure=peak(closure),
                         original_boundary=peak(Bw@original),refined_boundary=peak(Bw@combined),
                         triangular_residual_before=before,triangular_residual_after=peak(Rw@v-e),
                         coordinate_change=peak(original-combined)))
        arrays[str(index)] = np.array([total,combination,factorization,triangular,closure],dtype=wide)
        print(f'Column {index}: map {rows[-1]["original_map"]:.3e} -> {rows[-1]["refined_map"]:.3e}',flush=True)
    paths = [Path(__file__)]+[ROOT/'scripts'/f'{name}.py' for name in ('sgb_factored_map','sgb_factored_infinity','sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_rotating_clustered')]
    report = dict(selected=selected,selection='Three largest map-error columns, three largest constraint-error columns, plus0,middle,last; union.',
                  rows=rows,longdouble_mantissa_bits=int(np.finfo(wide).nmant),refinement_steps=3,
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Selected-column diagnosis only. Frozen double null space/QR, extended triangular refinement and combination. No full-map pass, fit or convergence.')
    return report,arrays


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    report,arrays = compute()
    if args.verify:
        compare(json.loads((OUT/'report.json').read_text()),report)
        saved = np.load(OUT/'signed-components.npz')
        for key,value in arrays.items():
            assert np.array_equal(value,saved[key])
        print('Stage audit replay passed')
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        np.savez_compressed(OUT/'signed-components.npz',**arrays)
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
