"""Elementary CP Schur-channel robustness certificate with fixed controls."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scripts.gme_channel_baseline import partial_transpose

EDGE = np.array([[(i^j) in (1,2) for j in range(4)] for i in range(4)])
OPPOSITE = np.array([[(i^j)==3 for j in range(4)] for i in range(4)])


def error_bound(epsilon):
    if not np.isfinite(epsilon) or not 0<=epsilon<=2:
        raise ValueError('Complex correlation error must be in [0,2]')
    return float(np.sqrt((8*epsilon**2+4*min(2.,4*epsilon)**2)/16))


def combined_error(amplitude, phase):
    if not 0<=amplitude<=1 or not 0<=phase<=np.pi:
        raise ValueError('Amplitude/phase intervals outside declared domain')
    return float(min(2.,amplitude+2*np.sin(phase/2)))


def evaluate(correlation, unitary):
    c = np.asarray(correlation,dtype=complex)
    u = np.diag(unitary)
    phase = np.outer(u,u.conj())
    if c.shape!=(4,4) or not np.isfinite(c).all() or not np.allclose(c,c.conj().T,atol=1e-12,rtol=0) or not np.allclose(np.diag(c),1,atol=1e-12,rtol=0):
        raise ValueError('Hermitian unit-diagonal correlation matrix required')
    eigen = np.linalg.eigvalsh(c)
    if eigen.min() < -1e-12:
        raise ValueError('Correlation matrix is not positive semidefinite')
    d = c/phase
    epsilon = float(np.max(np.abs(d[EDGE]-1)))
    b = error_bound(epsilon)
    rho, ideal = c/4, phase/4
    ideal_min = float(np.linalg.eigvalsh(partial_transpose(ideal)).min())
    actual_min = float(np.linalg.eigvalsh(partial_transpose(rho)).min())
    upper = ideal_min+b
    frobenius = float(np.linalg.norm(rho-ideal))
    opposite = float(np.max(np.abs(d[OPPOSITE]-1)))
    return dict(epsilon=epsilon,bound=b,ppt_min=actual_min,ideal_ppt_min=ideal_min,
        ppt_min_upper_bound=upper,certifies=upper < -1e-12,
        frobenius_error=frobenius,opposite_error=opposite,
        passed=bool(frobenius<=b+1e-12 and opposite<=min(2.,4*epsilon)+1e-12 and actual_min<=upper+1e-12),
        correlation_min_eigenvalue=float(eigen.min()))


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/derived/gme-channel-baseline-v1'
    receipt = source/'checks.json'
    archive = source/'matrices.npz'
    baseline = json.loads(receipt.read_text())
    assert baseline['passed']
    assert hashlib.sha256(archive.read_bytes()).hexdigest()==baseline['archive_sha256']
    with np.load(archive) as a:
        unitary = a['unitary'].copy()
    paths = [Path(__file__),archive,receipt,root/'scripts/gme_channel_baseline.py',
             root/'docs/gme_channel_robustness_protocol_20260925.md']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/gme-channel-robustness-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes,dephasing=[0,.0005,.03,.05,1],
        planar_angles=[.001,.03,.1,.5],assumption='Exact population preservation and CP'),indent=2)+'\n')
    u = np.diag(unitary)
    phase = np.outer(u,u.conj())
    rows, matrices = [],{}
    for p in (0.,.0005,.03,.05,1.):
        c = (1-p)*phase+p*np.eye(4)
        check = evaluate(c,unitary)
        expected = -(1-p)*baseline['analytic_negativity']+p/4
        check['mixture_formula_error'] = abs(check['ppt_min']-expected)
        check['passed'] = check['passed'] and check['mixture_formula_error']<1e-12
        rows.append(dict(family='dephasing',parameter=p,**check))
        matrices['dephasing_'+str(p)] = c
    for angle in (.001,.03,.1,.5):
        theta = np.array([0,angle,angle,2*angle])
        v = np.column_stack([np.cos(theta),np.sin(theta)])
        c = phase*(v@v.T)
        rows.append(dict(family='planar_gram',parameter=angle,**evaluate(c,unitary)))
        matrices['planar_'+str(angle)] = c
    no_entanglement = next(r for r in rows if r['family']=='dephasing' and r['parameter']==1)
    assert not no_entanglement['certifies'] and no_entanglement['ppt_min']>=0
    threshold = baseline['analytic_negativity']*np.sqrt(2)/3
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    np.savez_compressed(out/'correlations.npz',**matrices)
    result = dict(passed=all(r['passed'] for r in rows),epsilon_strict_threshold=float(threshold),
        rows=rows,archive_sha256=hashlib.sha256((out/'correlations.npz').read_bytes()).hexdigest())
    (out/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__=='__main__':
    main()
