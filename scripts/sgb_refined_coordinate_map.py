"""Full refined coordinate-map construction and unchanged safety gates."""
import argparse
from concurrent.futures import ProcessPoolExecutor
import hashlib
import json
import multiprocessing as multiprocessing
from pathlib import Path
import numpy as np
from scipy.linalg import null_space,qr,solve_triangular
from scipy.sparse import csr_matrix
from sgb_factored_map import constraints
from sgb_rotating_clustered import compare

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/sgb-refined-coordinate-map-v1'
WORKERS = 16


def setup():
    global M,B,Z,Q,R,Zw,Rw,Bw,Qw,Mw
    M,B = constraints(.85,26,30)
    Z = null_space(B,rcond=1e-11)
    Q,R = qr(M@Z,mode='economic')
    Zw,Rw,Bw,Qw = [np.asarray(v,dtype=np.longdouble) for v in (Z,R,B,Q)]
    Mw = csr_matrix(M.astype(np.longdouble))


def column(index):
    e = np.zeros(R.shape[0],dtype=np.longdouble)
    e[index] = 1
    v = solve_triangular(R,np.asarray(e,dtype=float)).astype(np.longdouble)
    for _ in range(3):
        v += solve_triangular(R,np.asarray(e-Rw@v,dtype=float)).astype(np.longdouble)
    return Zw@v


def build_block(indices):
    return np.column_stack([column(i) for i in indices])


def audit_block(indices):
    t = AUDIT_T[:,indices]
    mapped = AUDIT_MAPPED[:,indices]
    identity = np.zeros((AUDIT_MAPPED.shape[1],len(indices)),dtype=np.longdouble)
    identity[indices,np.arange(len(indices))] = 1
    peak = lambda v:float(np.max(abs(v)))
    return dict(map_error=peak(mapped-Qw[:,indices]),
                gram_error=peak(AUDIT_MAPPED.T@mapped-identity),
                constraint_error=peak(Bw@t),
                span_error=peak(t-Zw@(Zw.T@t)))


def full_audit(transform):
    global AUDIT_T,AUDIT_MAPPED
    AUDIT_T = np.asarray(transform,dtype=np.longdouble)
    AUDIT_MAPPED = Mw@AUDIT_T
    blocks = [list(range(i,min(i+64,transform.shape[1]))) for i in range(0,transform.shape[1],64)]
    with ProcessPoolExecutor(max_workers=WORKERS,mp_context=multiprocessing.get_context('fork')) as pool:
        rows = list(pool.map(audit_block,blocks))
    result = {key:max(row[key] for row in rows) for key in rows[0]}
    result['passed'] = bool(max(result.values())<1e-8)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify',action='store_true')
    args = parser.parse_args()
    setup()
    path = OUT/'transform.npz'
    if args.verify:
        prior = json.loads((OUT/'report.json').read_text())
        assert hashlib.sha256(path.read_bytes()).hexdigest()==prior['array_sha256']
        saved = np.load(path)
        transform = saved['extended']
        for i in (0,771,1539,1540,1541,1542):
            assert np.array_equal(column(i),transform[:,i])
        assert np.array_equal(saved['rounded'],transform.astype(float))
    else:
        OUT.mkdir(parents=True,exist_ok=False)
        blocks = [list(range(i,min(i+32,Z.shape[1]))) for i in range(0,Z.shape[1],32)]
        with ProcessPoolExecutor(max_workers=WORKERS,mp_context=multiprocessing.get_context('fork')) as pool:
            built = []
            for index,block in enumerate(pool.map(build_block,blocks)):
                built.append(block)
                if (index+1)%8==0:
                    print(f'Constructed {index+1}/{len(blocks)} blocks',flush=True)
        transform = np.concatenate(built,axis=1)
        np.savez_compressed(path,extended=transform,rounded=transform.astype(float))
    print('Auditing complete extended map',flush=True)
    extended = full_audit(transform)
    print('Auditing complete rounded map',flush=True)
    rounded = full_audit(transform.astype(float))
    paths = [Path(__file__)]+[ROOT/'scripts'/f'{name}.py' for name in
        ('sgb_factored_map','sgb_factored_infinity','sgb_kappa_coefficient_rows','sgb_rotating_boundaries','sgb_rotating_clustered')]
    report = dict(shape=list(transform.shape),workers=WORKERS,gate=1e-8,extended=extended,rounded=rounded,
                  array_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  hashes={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='All columns and all four gates, longdouble audit arithmetic for both variants. Same double nullspace/QR, three refinement steps, extended accumulation. No fit or convergence. Verification rebuilds six prescribed columns and reruns every gate on the saved whole map.')
    if args.verify:
        compare(prior,report)
        print('Full saved-map audit and six reconstruction checks passed')
    else:
        (OUT/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
