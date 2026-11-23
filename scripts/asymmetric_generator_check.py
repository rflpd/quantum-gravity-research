"""Literal equation and positivity checks; not a test of original TD gravity."""
import hashlib
import json
from pathlib import Path
import numpy as np
import mpmath as mp
from scipy.linalg import expm


def real_matrix(a, b, literal=False):
    return np.array([[(a+b).real, (1 if literal else -1)*(a-b).imag],
                     [(a+b).imag, (a-b).real]])


def evolve(p, c, mu1, mu2, t=.001):
    a = np.array([[-1., -1., 0.], [1., -1., 0.], [2*mu1, -2*mu2, 0.]])
    x, y, pop = expm(t*a)@np.array([c.real, c.imag, p])
    result = np.array([[pop, x+1j*y], [x-1j*y, 1-pop]])
    k = -1+1j
    exact_c = c*np.exp(k*t)
    exact_p = p+2*np.real((mu1+1j*mu2)*c*np.expm1(k*t)/k)
    exact = np.array([[exact_p, exact_c], [exact_c.conjugate(), 1-exact_p]])
    return result, exact


def check_pair(mu1, mu2):
    eps = .01
    norm = np.hypot(mu1, mu2)
    p = 1-eps**2
    c = eps*np.sqrt(1-eps**2)*(mu1-1j*mu2)/norm
    rho, exact = evolve(p, c, mu1, mu2)
    derivative = (1-2*p)*2*norm*eps*np.sqrt(1-eps**2)+2*abs(c)**2
    with mp.workdps(80):
        e, u, v, t = map(mp.mpf, ('.01', str(mu1), str(mu2), '.001'))
        p0 = 1-e*e
        c0 = e*mp.sqrt(1-e*e)*(u-1j*v)/mp.sqrt(u*u+v*v)
        k = mp.mpc(-1, 1)
        ct = c0*mp.exp(k*t)
        pt = p0+2*mp.re((u+1j*v)*c0*mp.expm1(k*t)/k)
        det = pt*(1-pt)-abs(ct)**2
        high_precision = mp.nstr(det, 60)
    return dict(mu1=mu1, mu2=mu2, initial_p=p, initial_c=[c.real, c.imag],
                determinant_derivative=float(derivative),
                minimum_eigenvalue=float(np.linalg.eigvalsh(rho).min()),
                determinant=float(np.linalg.det(rho).real),
                determinant_80digit=high_precision,
                closed_solution_error=float(np.max(abs(rho-exact))),
                passed=bool(np.max(abs(rho-exact))<1e-12 and det < -1e-8
                            and np.linalg.eigvalsh(rho).min() < -1e-8 and derivative < 0))


def main():
    root = Path(__file__).resolve().parents[1]
    folder = root/'data/raw/asymmetric-generator-source-v1'
    receipt = json.loads((folder/'receipt.json').read_text())
    assert hashlib.sha256((folder/'proposal-v2.pdf').read_bytes()).hexdigest() == receipt['sha256']
    paths = [Path(__file__), folder/'proposal-v2.pdf', folder/'receipt.json',
             root/'docs/asymmetric_generator_protocol_20260925.md',
             root/'tests/test_asymmetric_generator_check.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/asymmetric-generator-check-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes), indent=2)+'\n')
    rows = [check_pair(*pair) for pair in ((.1, 0.), (0., .1), (.1, .1))]
    a, b, c = -1+1j, 0j, 1j
    expected = a*c+b*c.conjugate()
    vector = np.array([c.real, c.imag])
    correct = real_matrix(a,b)@vector
    literal = real_matrix(a,b,True)@vector
    control, _ = evolve(.9999, .01*np.sqrt(.9999), 0., 0.)
    result = dict(rows=rows, correct_matrix_error=float(abs(correct[0]+1j*correct[1]-expected)),
                  literal_matrix_error=float(abs(literal[0]+1j*literal[1]-expected)),
                  valid_control_minimum_eigenvalue=float(np.linalg.eigvalsh(control).min()))
    result['passed'] = bool(all(r['passed'] for r in rows) and result['correct_matrix_error']<1e-12
                            and result['literal_matrix_error']>1 and result['valid_control_minimum_eigenvalue']>=0)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p,h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
