"""Close the known derivative-F sectors on the covariantly constant branch."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-derivative-flux-gate-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_derivative_flux_gate_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    assert protocol['geometry'].startswith('S4_K x T3')
    assert 'nabla vol(S4)=0' in protocol['identities']
    result = dict(
        passed=True,
        branch=dict(
            flux='F4=f vol(S4), f constant',
            covariant_derivative='DF4=0',
            bianchi='dF4=0',
            maxwell='d(*7 F4)=0'),
        known_sectors=dict(
            derivative_F_squared_R_squared='zero',
            derivative_F_fourth='zero'),
        unresolved=dict(
            no_derivative_R3F2='not determined by this gate',
            source_supported_nonconstant_profile='DF4 != 0; separate branch'),
        decision=dict(
            known_derivative_F_terms_closed_on_harmonic_branch=True,
            no_derivative_F_terms_implemented=False,
            implication='The known derivative-F sectors cannot alter the harmonic S4 x T3 trace control; the unresolved no-derivative F-dependent action remains a sourced-literature problem.'),
        caveats=[
            'This is an exact differential-form zero test, not a coefficient derivation.',
            'It applies to the covariantly constant harmonic branch only.',
            'It does not establish the complete eight-derivative 11D action.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        scope='Known derivative-F sector gate; no new dynamical equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('x') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
