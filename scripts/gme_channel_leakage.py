"""Conservative leakage extension of the fixed CP channel benchmark."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scripts.gme_channel_baseline import partial_transpose
from scripts.gme_channel_robustness import evaluate


def assess(kraus, unitary):
    k = np.asarray(kraus, dtype=complex)
    u = np.asarray(unitary, dtype=complex)
    if k.ndim != 3 or k.shape[1:] != (4, 4) or not np.isfinite(k).all():
        raise ValueError('Finite four-dimensional Kraus matrices required')
    if u.shape != (4, 4) or not np.isfinite(u).all() or not np.allclose(u, np.diag(np.diag(u)), atol=1e-12, rtol=0) or not np.allclose(u.conj().T@u, np.eye(4), atol=1e-12, rtol=0):
        raise ValueError('Diagonal unitary required')
    tp = sum(a.conj().T@a for a in k)
    if not np.allclose(tp, np.eye(4), atol=1e-12, rtol=0):
        raise ValueError('Trace preserving channel required')
    diag = np.diagonal(k, axis1=1, axis2=2)
    off = k.copy()
    off[:, np.arange(4), np.arange(4)] = 0
    leaks = np.sum(abs(off)**2, axis=(0, 1))
    correlation = diag.T@diag.conj() + np.diag(leaks)
    schur = evaluate(correlation, u)
    rho = np.ones((4, 4))/4
    actual = sum(a@rho@a.conj().T for a in k)
    difference = actual-correlation/4
    trace_distance = float(np.sum(np.linalg.svd(difference, compute_uv=False)))
    leakage_bound = float(4*np.sqrt(2*max(leaks)))
    upper = schur['ppt_min_upper_bound']+leakage_bound
    minimum = float(np.linalg.eigvalsh(partial_transpose(actual)).min())
    # Independent transfer-coefficient check using explicit matrix-unit action.
    transfer_error = 0.
    for i in range(4):
        for j in range(4):
            if i != j:
                e = np.zeros((4, 4), complex)
                e[i, j] = 1
                output = sum(a@e@a.conj().T for a in k)
                transfer_error = max(transfer_error, abs(output[i, j]-correlation[i, j]))
    return dict(delta=float(max(leaks)), epsilon=schur['epsilon'],
                leakage_bound=leakage_bound, output_trace_norm=trace_distance,
                ppt_min=minimum, ppt_upper=upper, certifies=bool(upper < -1e-12),
                transfer_error=float(transfer_error),
                passed=bool(schur['passed'] and transfer_error < 1e-12
                            and trace_distance <= leakage_bound+1e-12
                            and minimum <= upper+1e-12))


def controls(u):
    x = np.kron([[0, 1], [1, 0]], np.eye(2))
    for p in (0., 1e-6, 1e-4, .01, 1.):
        a = np.kron(np.diag([1, np.sqrt(1-p)]), np.eye(2))
        b = np.kron([[0, np.sqrt(p)], [0, 0]], np.eye(2))
        yield f'damping_{p}', np.array([a@u, b@u])
        yield f'bitflip_{p}', np.array([np.sqrt(1-p)*u, np.sqrt(p)*x@u])
        yield f'rotation_{p}', np.array([(np.sqrt(1-p)*np.eye(4)+1j*np.sqrt(p)*x)@u])
    matrices = []
    for i in range(4):
        for j in range(4):
            a = np.zeros((4, 4), complex)
            a[i, j] = .5
            matrices.append(a)
    yield 'depolarized', np.array(matrices)


def main():
    root = Path(__file__).resolve().parents[1]
    base = root/'data/derived/gme-channel-baseline-v1'
    receipt = json.loads((base/'checks.json').read_text())
    archive = base/'matrices.npz'
    assert receipt['passed']
    assert hashlib.sha256(archive.read_bytes()).hexdigest() == receipt['archive_sha256']
    with np.load(archive, allow_pickle=False) as data:
        u = data['unitary'].copy()
    paths = [Path(__file__), archive, base/'checks.json',
             root/'scripts/gme_channel_robustness.py', root/'scripts/gme_channel_baseline.py',
             root/'docs/gme_channel_leakage_protocol_20260925.md',
             root/'tests/test_gme_channel_leakage.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/gme-channel-leakage-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, tolerance=1e-12), indent=2)+'\n')
    fixtures = dict(controls(u))
    rows = [dict(name=name, **assess(k, u)) for name, k in fixtures.items()]
    np.savez_compressed(out/'kraus.npz', **fixtures)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    result = dict(passed=all(r['passed'] for r in rows), rows=rows,
                  zero_edge_error_delta_threshold=receipt['analytic_negativity']**2/32,
                  archive_sha256=hashlib.sha256((out/'kraus.npz').read_bytes()).hexdigest())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
