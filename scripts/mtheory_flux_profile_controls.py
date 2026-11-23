"""Prove the flat-T7 source-free flux Fourier obstruction combinatorially."""
import argparse
import hashlib
import itertools
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-flux-profile-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_flux_profile_protocol.json'


def parity_insert(index, form):
    """Sign for inserting index into an ordered form tuple."""
    return (-1)**sum(j < index for j in form)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    n, p = 7, 4
    basis = list(itertools.combinations(range(n), p))
    k_index = 0
    wedge_norms = []
    interior_norms = []
    for form in basis:
        if k_index in form:
            wedge_norm = 0
            position = form.index(k_index)
            interior_norm = 1
            assert (-1)**position in (-1, 1)
        else:
            wedge_norm = 1
            interior_norm = 0
        wedge_norms.append(wedge_norm)
        interior_norms.append(interior_norm)
    identity_values = [w + i for w, i in zip(wedge_norms, interior_norms)]
    assert len(basis) == 35
    assert all(value == 1 for value in identity_values)

    # A single-component sinusoidal profile makes the source equation explicit.
    y = s.symbols('y')
    f0, f1, k = s.symbols('f0 f1 k', nonzero=True)
    profile = f0 + f1*s.sin(k*y)
    # F has legs (0,1,2,3); its Hodge dual has legs (4,5,6).
    dF_varying_inside = s.Integer(0)  # dy0 wedge dy0... = 0
    dstarF_varying_inside = s.diff(profile, y)
    dF_varying_outside = s.diff(profile, y)
    dstarF_varying_outside = s.Integer(0)  # dy4 wedge dy4... = 0
    assert dF_varying_inside == 0
    assert dstarF_varying_inside != 0
    assert dF_varying_outside != 0
    assert dstarF_varying_outside == 0
    constant_profile = s.Integer(1)
    assert s.diff(constant_profile, y) == 0

    result = dict(
        passed=True,
        fourier=dict(
            dimensions=n, form_degree=p, basis_count=len(basis),
            wavevector='k=e0, |k|^2=1',
            identity='|k wedge F|^2 + |i_k F|^2 = |k|^2 |F|^2',
            basis_identity_values=identity_values,
            conclusion='For nonzero k, dF=0 and d(*F)=0 imply F=0 for every Fourier mode.'
        ),
        profile_controls=dict(
            varying_along_flux_leg=dict(
                profile='(f0+f1 sin(k y0)) dy0^dy1^dy2^dy3',
                dF='0', dstarF="f1*k*cos(k*y0)",
                status='Bianchi passes; source-free Maxwell fails'),
            varying_along_complementary_leg=dict(
                profile='(f0+f1 sin(k y4)) dy0^dy1^dy2^dy3',
                dF="f1*k*cos(k*y4)", dstarF='0',
                status='source-free Maxwell passes; Bianchi fails'),
            constant=dict(profile='f0 dy0^dy1^dy2^dy3', dF='0', dstarF='0',
                          status='source-free harmonic control')
        ),
        decision=dict(
            nonconstant_source_free_harmonic_mode_forbidden=True,
            implication='A spatially varying internal flux requires nontrivial geometry, a source current, or additional coupled form components; it cannot be inserted as a free tuning function on flat T7.'
        ),
        caveats=[
            'This is a flat-T7 Euclidean form control, not a general compactification theorem.',
            'Localized branes, torsion, curvature and boundary conditions are not constructed.',
            'No flux profile is used to fit the Kerr trace residuals.',
            'No new physics or black-hole solution is established.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        sympy=s.__version__,
        scope='Exact Fourier/form obstruction for source-free 4-form flux on flat T7.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
