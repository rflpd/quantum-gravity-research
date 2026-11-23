"""Fixed two-setting nuisance-rank audit, including common mass scale."""
import hashlib
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scripts.asymmetric_phase_audit import K
from scripts.asymmetric_identifiability import BASE, HOLDS, components

LENGTHS = (.08, .10)
SPEED = .10/1.67


def spatial_components(length, z=0., mass_scale=1.):
    if not np.isfinite(length) or length <= 0:
        raise ValueError('Positive finite length required')
    m1, m2, d1, d2 = BASE.astype(np.result_type(z, mass_scale, float))
    m1, m2 = m1*mass_scale, m2*mass_scale
    d1, d2 = d1+z, d2-z
    if min(np.real(d1), np.real(d2)) <= length/2:
        raise ValueError('Sources must lie outside arm interval')
    q = K*length*(m1/(d1*d1-length*length/4)-m2/(d2*d2-length*length/4))
    ramp_time = length/SPEED
    r = -4*K*ramp_time/length*(m1*np.log1p(-length**2/(4*d1*d1))-
                              m2*np.log1p(-length**2/(4*d2*d2)))
    return np.array([q, r])


def direct(length, hold):
    m1, m2, d1, d2 = BASE
    def v(x):
        return -K*(m1/(d1+x)+m2/(d2-x))
    def omega(s):
        return v(s/2)-v(-s/2)
    ramp_time = length/SPEED
    return hold*omega(length)+2*quad(lambda t: omega(SPEED*t), 0, ramp_time,
                                   epsabs=1e-13, epsrel=1e-12)[0]


def projection(signal, nuisance):
    fit = np.linalg.lstsq(nuisance, signal, rcond=None)[0]
    residual = signal-nuisance@fit
    singular = np.linalg.svd(np.column_stack([signal, nuisance]), compute_uv=False)
    return dict(projected_norm=float(np.linalg.norm(residual)),
                projected_fraction=float(np.linalg.norm(residual)/np.linalg.norm(signal)),
                singular_values=singular.tolist(),
                rank=int(sum(singular>singular[0]*1e-10)))


def diagnose():
    signal, position, ids = [], [], []
    direct_errors, derivative_errors = [], []
    for i, length in enumerate(LENGTHS):
        q, r = spatial_components(length)
        dq, dr = spatial_components(length, 1e-20j).imag/1e-20
        fd = (spatial_components(length, 1e-7)-spatial_components(length, -1e-7))/2e-7
        derivative_errors.append(float(max(abs((fd-[dq, dr])/[dq, dr]))))
        for hold in HOLDS:
            value = hold*q+r
            signal.append(value)
            position.append(.001*(hold*dq+dr))
            ids.append(i)
            direct_errors.append(abs(value-direct(length, hold)))
    signal, position, ids = np.array(signal), np.array(position), np.array(ids)
    masks = np.column_stack([ids==i for i in range(2)]).astype(float)
    rows = []
    for separate_z in (False, True):
        for separate_b in (False, True):
            z = position[:, None]*masks if separate_z else position[:, None]
            b = masks if separate_b else np.ones((len(signal), 1))
            nuisance = np.column_stack([z, b])
            rows.append(dict(separate_position=separate_z, separate_readout=separate_b,
                             **projection(signal, nuisance),
                             with_mass_scale=projection(signal, np.column_stack([nuisance, signal]))))
    finite_errors = []
    for a in (-.01, .01):
        for length in LENGTHS:
            base = spatial_components(length)
            scaled = spatial_components(length, mass_scale=1+a)
            finite_errors.extend(abs(HOLDS*(scaled[0]-(1+a)*base[0])+scaled[1]-(1+a)*base[1]))
    compatibility = float(max(abs(spatial_components(.10)-components(0.))))
    independent = next(r for r in rows if r['separate_position'] and r['separate_readout'])
    return dict(rows=rows, signal=signal.tolist(), position_derivative_per_mm=position.tolist(),
                direct_phase_max_error=float(max(direct_errors)),
                derivative_max_relative_error=max(derivative_errors),
                baseline_compatibility_error=compatibility,
                finite_mass_scaling_max_error=float(max(finite_errors)),
                passed=bool(max(direct_errors)<1e-10 and max(derivative_errors)<1e-7
                            and compatibility<1e-12 and max(finite_errors)<1e-12
                            and rows[0]['projected_norm']>1e-6
                            and independent['projected_norm']<1e-12
                            and all(r['with_mass_scale']['projected_norm']<1e-12 for r in rows)))


def main():
    root = Path(__file__).resolve().parents[1]
    prior = root/'data/derived/asymmetric-identifiability-v1/design.json'
    for p, h in json.loads(prior.read_text())['hashes'].items():
        assert hashlib.sha256((root/p).read_bytes()).hexdigest() == h
    paths = [prior, Path(__file__), root/'scripts/asymmetric_identifiability.py',
             root/'scripts/asymmetric_phase_audit.py',
             root/'docs/asymmetric_two_setting_protocol_20260925.md',
             root/'tests/test_asymmetric_two_setting.py']
    hashes = {str(p.relative_to(root)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    out = root/'data/derived/asymmetric-two-setting-v1'
    out.mkdir(exist_ok=False)
    (out/'design.json').write_text(json.dumps(dict(hashes=hashes, lengths=LENGTHS,
                                                  holds=HOLDS.tolist(), speed=SPEED), indent=2)+'\n')
    result = diagnose()
    assert all(hashlib.sha256((root/p).read_bytes()).hexdigest() == h for p, h in hashes.items())
    (out/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result))


if __name__ == '__main__':
    main()
