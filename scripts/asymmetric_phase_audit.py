"""Fixed source geometry and calibration derivatives; no experimental inference."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad

K = 6.67430e-11*(133*1.66053906660e-27)/1.054571817e-34
L, T, H = .1, 1.67, 4.


def rates(p, length=L):
    m1, m2, d1, d2 = p
    return (K*length*(m1/d1**2-m2/d2**2),
            K*length*(m1/(d1**2-length**2/4)-m2/(d2**2-length**2/4)))


def phase(p):
    m1, m2, d1, d2 = p
    ramp = -4*K*T/L*(m1*np.log1p(-L**2/(4*d1**2))-m2*np.log1p(-L**2/(4*d2**2)))
    return H*rates(p)[1]+ramp


def classical(p):
    return (H+T)*rates(p)[0]


def gradient(p):
    m1, m2, d1, d2 = p
    return K*L*(H+T)*np.array([1/d1**2, -1/d2**2, -2*m1/d1**3, 2*m2/d2**3])


def difference_gradient(fn, p):
    result = []
    for i in range(4):
        step = np.zeros(4)
        step[i] = p[i]*1e-5
        result.append((fn(p+step)-fn(p-step))/(2*step[i]))
    return np.array(result)


def direct_phase(p):
    m1, m2, d1, d2 = p
    def potential_over_hbar(x):
        return -K*(m1/(d1+x)+m2/(d2-x))
    def omega(length):
        return potential_over_hbar(length/2)-potential_over_hbar(-length/2)
    ramp, error = quad(lambda t: omega(L*t/T), 0, T, epsabs=1e-13, epsrel=1e-12)
    return H*omega(L)+2*ramp, 2*error


def check(gap):
    d1 = L/2+.0063+gap
    p = np.array([.02, .04, d1, d1*np.sqrt(2)])
    full = float(phase(p))
    direct, error = direct_phase(p)
    analytic = gradient(p)
    fd = difference_gradient(classical, p)
    full_gradient = []
    for i in range(4):
        perturbed = p.astype(complex)
        perturbed[i] += 1e-20j
        full_gradient.append(phase(perturbed).imag/1e-20)
    full_gradient = np.array(full_gradient)
    full_fd = difference_gradient(phase, p)
    derivative_error = float(np.max(abs((analytic-fd)/analytic)))
    full_derivative_error = float(np.max(abs((full_gradient-full_fd)/full_gradient)))
    center = float(analytic[2]-analytic[3])
    return dict(gap_m=gap, parameters=p.tolist(), quantum_rate=float(rates(p)[1]),
                hold_phase=float(H*rates(p)[1]), full_phase=full,
                ramp_phase=full-float(H*rates(p)[1]), classical_phase=float(classical(p)),
                direct_phase=float(direct), quadrature_error=float(error),
                classical_gradient=analytic.tolist(), full_gradient=full_gradient.tolist(),
                midpoint_gradient_rad_per_m=center,
                one_percent_classical_residual_allowances=(.01*abs(full)/abs(analytic)).tolist(),
                one_percent_midpoint_allowance_m=.01*abs(full)/abs(center),
                derivative_relative_error=derivative_error,
                full_derivative_relative_error=full_derivative_error,
                passed=bool(abs(full-direct)<1e-10 and abs(classical(p))<1e-12
                            and derivative_error<1e-7 and full_derivative_error<1e-7))


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/raw/gme-observable-audit-v1/proposal-v2.html'
    receipt = json.loads((source.parent/'receipts.json').read_text())
    assert hashlib.sha256(source.read_bytes()).hexdigest() == receipt['sources'][0]['sha256']
    paths = [source, Path(__file__), root/'docs/asymmetric_phase_protocol_20260925.md',
             root/'tests/test_asymmetric_phase_audit.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/asymmetric-phase-audit-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, K=K, L=L, T=T, H=H), indent=2)+'\n')
    rows = [check(gap) for gap in (.001, .003)]
    result = dict(rows=rows, passed=all(r['passed'] for r in rows),
                  caption_separation_m=.006*T, main_text_separation_m=.06*T,
                  experimental_calibration_qualified=False)
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
