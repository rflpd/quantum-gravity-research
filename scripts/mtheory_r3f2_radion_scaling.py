"""Derive radion exponents for the partial product R3F2 shapes."""
import argparse
import hashlib
import json
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-r3f2-radion-scaling-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_r3f2_radion_scaling_protocol.json'
BASIS_REPORT = ROOT / 'data/derived/mtheory-r3f2-basis-controls-v1/report.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-gb-shape-match-v1/report.json'


def exponent_over_b(external_curvature_count):
    # Measure + three R factors + two internal F factors, after a=-7b/2.
    p = external_curvature_count
    q = 3 - p
    return 4 * Fraction(-7, 2) + 7 - 2 * Fraction(-7, 2) * p - 2 * q - 8


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    basis = json.loads(BASIS_REPORT.read_text())
    shape = json.loads(SHAPE_REPORT.read_text())
    assert basis['passed'] and shape['passed']
    monomials = basis['polynomial_coefficients']['monomials']
    coefficients = basis['polynomial_coefficients']['values']
    exponents = {str(p): exponent_over_b(p) for p in range(4)}
    assert exponents == {'0': Fraction(-21), '1': Fraction(-12),
                         '2': Fraction(-3), '3': Fraction(6)}
    term_ledger = []
    for index, values in enumerate(coefficients, start=1):
        entries = []
        for p, value in zip((3, 2, 1, 0), values):
            if value:
                entries.append(dict(
                    monomial=monomials[3 - p],
                    external_curvature_count=p,
                    product_coefficient=value,
                    radion_exponent_over_b=str(exponent_over_b(p))))
        term_ledger.append(dict(term=index, entries=entries))
    b5 = next(item for item in term_ledger if item['term'] == 5)
    b29 = next(item for item in term_ledger if item['term'] == 29)
    assert b5['entries'][0]['radion_exponent_over_b'] == '-3'
    assert b29['entries'][0]['radion_exponent_over_b'] == '6'
    match_factor = Fraction(48)
    # 7 lambda GB4 + (-3)b*c5*(48 K f^2 GB4) = 0, divided by b.
    required_c5_over_lambda = Fraction(7, 3) / match_factor
    result = dict(
        passed=True,
        protocol=protocol,
        warp_constraint='a=-7b/2',
        exponent_over_b={key: str(value) for key, value in exponents.items()},
        term_ledger=term_ledger,
        special_terms=dict(
            B21_5=dict(
                mixed_shape='1152 X^2 Y f^2',
                Kerr_shape='48 K f^2 GB4',
                radion_exponent_over_b='-3',
                radion_source_factor_over_b='-144 K f^2 GB4'),
            B21_29=dict(
                flat_shape='1152 X^3 f^2',
                radion_exponent_over_b='6',
                reason_not_GB4_shape='cubic external curvature on the flat-internal product')),
        source_matching=dict(
            assumed_GB_source='7 lambda b GB4',
            assumed_R3F2_source='-144 c5 b K f^2 GB4',
            required_c5_over_lambda='7/(144 K f^2)',
            unit_K_unit_f_value=float(required_c5_over_lambda),
            raw_shape_fit_c5='-7/48',
            raw_shape_fit_warning='The raw-shape coefficient -7/48 omits the B21[5] radion exponent -3 and is not the action coefficient under this flux convention.'),
        decision=dict(
            radion_scaling_derived=True,
            physical_coefficient_determined=False,
            implication='The curved B21[5] shape can cancel the toy GB radion source at the level of radial dependence, but the required action coefficient depends on K, fixed flux normalization and the missing supersymmetric completion.'),
        caveats=[
            'The fixed-coordinate-flux convention is an explicit assumption; a different flux variable changes the scaling ledger.',
            'The toy GB source is used only as the existing 4D comparison target.',
            'Metric variation, shape-modulus equations, flux quantization and the complete R3F2/DF/F2 action are absent.',
            'No physical coefficient or black-hole solution is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, BASIS_REPORT,
                             SHAPE_REPORT)},
        scope='Radion scaling ledger for product R3F2 shapes; no dynamical compactification.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
