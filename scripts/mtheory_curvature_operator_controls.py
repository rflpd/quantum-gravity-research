"""Product-geometry control for radion dependence of higher-curvature terms."""
import argparse
import hashlib
import json
from pathlib import Path

import sympy as s

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-curvature-operator-controls-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_curvature_operator_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    a, b, phi, k = s.symbols('a b phi k')
    R4, R7, GB4, GB7 = s.symbols('R4 R7 GB4 GB7')
    assert s.simplify(2*a + 7*b).subs(a, -s.Rational(7, 2)*b) == 0
    # Constant product metric: external curvature scales exp(-2a phi), internal exp(-2b phi).
    external_density = s.exp((4*a + 7*b - 4*a)*phi) * GB4
    cross_density = 2*s.exp((4*a + 7*b - 2*a - 2*b)*phi) * R4*R7
    internal_density = s.exp((4*a + 7*b - 4*b)*phi) * GB7
    einstein = {a: -s.Rational(7, 2)*b}
    flat = s.simplify(external_density.subs(einstein))
    cross = s.simplify(cross_density.subs(einstein))
    internal = s.simplify(internal_density.subs(einstein))
    assert flat == s.exp(7*b*phi)*GB4
    assert cross == 2*s.exp(-2*b*phi)*R4*R7
    assert internal == s.exp(-11*b*phi)*GB7
    linear_flat = s.simplify(s.diff(flat, phi).subs(phi, 0))
    assert linear_flat == 7*b*GB4
    R7_constant, GB7_constant = 7*6*k, 7*6*5*4*k**2
    assert R7_constant == 42*k and GB7_constant == 840*k**2
    # A constant radion does not create the scalar coupling; its fluctuation does.
    zero_radion = s.simplify(flat.subs(phi, 0))
    assert zero_radion == GB4
    result = dict(
        passed=True,
        einstein_frame='a=-7b/2',
        flat_internal=dict(density=str(flat), linear_radion_coefficient=str(linear_flat),
                           zero_radion=str(zero_radion)),
        curved_internal=dict(external_gb=str(flat), cross_ricci=str(cross),
                             internal_gb=str(internal), R7_constant=str(R7_constant),
                             GB7_constant=str(GB7_constant)),
        implications=[
            'A radion fluctuation can multiply the external 4D Gauss-Bonnet density at linear order.',
            'The coefficient depends on the warp/radion normalization and is not fixed by the operator name alone.',
            'Curved internal space adds radion-dependent R4 and potential-like terms.',
            'Derivative radion terms and omitted moduli must be included before a truncation claim.',
            'This toy Gauss-Bonnet reduction does not identify the actual 11D R^4 completion.'
        ],
        protocol=protocol,
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        sympy=s.__version__,
        scope='Exact constant-product scaling and linear radion expansion; no full compactification, omitted-field EOM, or physical black-hole prediction.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=False)
        with OUT.open('x') as stream:
            stream.write(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
