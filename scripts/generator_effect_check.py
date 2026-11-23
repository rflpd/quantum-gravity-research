"""Finite-map measurement-effect proof and nonzero-leakage scope controls."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scripts.asymmetric_generator_check import evolve


def leakage_bound(l0, l1):
    if not np.isfinite([l0, l1]).all() or not 0 <= l0 <= 1 or not 0 <= l1 <= 1:
        raise ValueError('Leakage probabilities required')
    return min((1-l0)*l1, l0*(1-l1))


def witness(mu1, mu2):
    k = -1+1j
    q = (mu1+1j*mu2)*np.expm1(k*.001)/k
    effect = np.array([[1, q.conjugate()], [q, 0]], complex)
    eigen, vectors = np.linalg.eigh(effect)
    psi = vectors[:, 0]
    rho = np.outer(psi, psi.conj())
    output, _ = evolve(rho[0,0].real, rho[0,1], mu1, mu2)
    probability = float(output[0,0].real)
    return dict(mu1=mu1, mu2=mu2, effect_minimum=float(eigen[0]),
                effect_determinant=float(np.linalg.det(effect).real),
                input_state_real=rho.real.tolist(), input_state_imag=rho.imag.tolist(),
                evolved_probability=probability,
                passed=bool(eigen[0]<-1e-10 and probability<-1e-10
                            and abs(probability-eigen[0])<1e-12
                            and abs(np.linalg.det(effect).real+abs(q)**2)<1e-12))


def rotation(theta):
    c,s = np.cos(theta),np.sin(theta)
    u = np.array([[c,-s],[s,c]])
    effect = u.T@np.diag([1.,0.])@u
    leak = float(s*s)
    bound = leakage_bound(leak, leak)
    return dict(angle=theta, leakage=leak, transfer_squared=float(abs(effect[0,1])**2),
                bound=bound, passed=bool(abs(abs(effect[0,1])**2-bound)<1e-12
                    and np.linalg.eigvalsh(effect).min()>-1e-12
                    and np.linalg.eigvalsh(np.eye(2)-effect).min()>-1e-12))


def main():
    root = Path(__file__).resolve().parents[1]
    prior = root/'data/derived/asymmetric-generator-check-v1/design.json'
    for p,h in json.loads(prior.read_text())['hashes'].items():
        assert hashlib.sha256((root/p).read_bytes()).hexdigest() == h
    paths = [prior, Path(__file__), root/'scripts/asymmetric_generator_check.py',
             root/'docs/generator_effect_protocol_20260925.md', root/'tests/test_generator_effect_check.py']
    hashes = {str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/generator-effect-check-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes),indent=2)+'\n')
    rows = [witness(*pair) for pair in ((.1,0.),(0.,.1),(.1,.1))]
    controls = [rotation(theta) for theta in (0.,.001,.1)]
    result = dict(witnesses=rows, leakage_controls=controls,
                  passed=all(r['passed'] for r in rows+controls))
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest()==h for p,h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
