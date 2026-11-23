"""Check independent product scale variations of the mixed R3F2 shape."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-product-variation-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_product_variation_protocol.json'
BASIS_REPORT = ROOT / 'data/derived/mtheory-r3f2-basis-controls-v1/report.json'
SCALING_REPORT = ROOT / 'data/derived/mtheory-r3f2-radion-scaling-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    basis = json.loads(BASIS_REPORT.read_text())
    scaling = json.loads(SCALING_REPORT.read_text())
    assert basis['passed'] and scaling['passed']
    alpha, beta, X, Y, f, lam, c5 = s.symbols(
        'alpha beta X Y f lambda c5')
    # Independent logarithmic scale factors: g4 -> e^(2 alpha)g4,
    # h7 -> e^(2 beta)h7. Fixed coordinate flux gives F^2 -> e^(-8 beta).
    gb_density = 24 * s.exp(7 * beta) * X**2
    b5_density = 1152 * s.exp(-3 * beta) * X**2 * Y * f**2
    assert s.diff(gb_density, alpha) == 0
    assert s.diff(b5_density, alpha) == 0
    gb_internal = s.diff(gb_density, beta).subs(beta, 0)
    b5_internal = s.diff(b5_density, beta).subs(beta, 0)
    assert gb_internal == 168 * X**2
    assert b5_internal == -3456 * X**2 * Y * f**2
    source = s.expand(lam * gb_internal + c5 * b5_internal)
    required = s.solve(source, c5)[0] / lam
    assert s.simplify(required - s.Rational(7, 144) / (Y * f**2)) == 0
    result = dict(
        passed=True,
        protocol=protocol,
        densities=dict(
            external_GB4='24 exp(7 beta) X^2',
            mixed_B21_5='1152 exp(-3 beta) X^2 Y f^2'),
        scale_variations=dict(
            external_GB4_alpha='0',
            mixed_B21_5_alpha='0',
            external_GB4_beta_at_zero='168 X^2',
            mixed_B21_5_beta_at_zero='-3456 X^2 Y f^2'),
        matching=dict(
            equation='lambda*d_beta(GB4)+c5*d_beta(B21[5])=0 at beta=0',
            required_c5_over_lambda='7/(144 Y f^2)',
            external_metric_variation_compatible=True,
            raw_density_fit_not_radion_fit=True),
        decision=dict(
            product_scale_variation_passes=True,
            full_metric_variation_available=False,
            implication='The mixed B21[5] term is compatible with the vanishing external variation of a constant-coefficient 4D Gauss-Bonnet density in this product control, while its internal-scale variation supplies the conditional matching ratio.'),
        caveats=[
            'This varies only two homogeneous product scale factors, not an arbitrary 11D metric.',
            'The complete R3F2 coefficients and DF/F2 completion remain unknown.',
            'Shape moduli, flux quantization, boundary terms and corrected black-hole equations are absent.',
            'No physical coefficient or new physics is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_REPORT,
                             SCALING_REPORT)},
        sympy=s.__version__,
        scope='Two-scale product variation of one mixed R3F2 shape; no full metric equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
