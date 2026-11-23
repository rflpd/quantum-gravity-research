"""Combine verified gates to identify the remaining curved-flux repair sector."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/derived/mtheory-shape-completion-boundary-v1/report.json'
PROTOCOL = ROOT / 'docs/mtheory_shape_completion_boundary_protocol.json'
DERIVATIVE_REPORT = ROOT / 'data/derived/mtheory-derivative-flux-gate-v1/report.json'
R4_REPORT = ROOT / 'data/derived/mtheory-r4-product-controls-v1/report.json'
SHAPE_REPORT = ROOT / 'data/derived/mtheory-r3f2-shape-modulus-v1/report.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    derivative = json.loads(DERIVATIVE_REPORT.read_text())
    r4 = json.loads(R4_REPORT.read_text())
    shape = json.loads(SHAPE_REPORT.read_text())
    assert derivative['passed'] and r4['passed'] and shape['passed']
    assert derivative['decision']['known_derivative_F_terms_closed_on_harmonic_branch']
    assert derivative['known_sectors']['derivative_F_squared_R_squared'] == 'zero'
    assert derivative['known_sectors']['derivative_F_fourth'] == 'zero'
    assert r4['tensor_checks']['x=1,y=1']['R4'] == 89856
    assert r4['symbolic']['reduced_density'].startswith('gamma*(9216*exp(21*b*phi)')
    assert r4['symbolic']['reduced_density'].endswith('80640*exp(-15*b*phi)*Y^4)')
    assert not shape['decision']['partial_shape_modulus_exact_cancellation']
    residual = shape['shape_equation']['fit']['relative_residual']
    assert residual > 0.1
    result = dict(
        passed=True,
        protocol=protocol,
        gates=dict(
            known_derivative_F_sectors=dict(
                status='closed_on_harmonic_branch',
                implication='cannot repair the S4 x T3 harmonic-flux shape equation'),
            named_pure_R4=dict(
                status='external_shape_independent_of_volume_preserving_internal_shape',
                implication='pure external R4 term supplies no varying shape source in this product control'),
            partial_R3F2=dict(
                status='shape_modulus_gate_fails',
                relative_residual=residual,
                implication='B21[5] radion rescue is not self-contained'),
        ),
        boundary=dict(
            remaining_required_sector='form-dependent no-derivative completion and/or omitted moduli/flux backreaction',
            coefficient_guessing_prohibited=True,
            full_11d_no_go=False),
        decision=dict(
            known_routes_narrowed=True,
            scalar_only_curved_flux_rescue_not_closed=True,
            next_gate='derive or source the form-dependent completion and vary the full flux, shape and metric equations together'),
        caveats=[
            'The pure R4 statement is restricted to the named on-shell product representative.',
            'The shape gate is a homogeneous S4/T3 control, not the full 27-modulus compactification.',
            'A missing sector could change the conclusion; no complete 11D action is available.',
            'No new physics, quantum-gravity solution or black-hole prediction is established.'],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL, DERIVATIVE_REPORT,
                             R4_REPORT, SHAPE_REPORT)},
        scope='Combined route-selection ledger for omitted curved-flux sectors; no dynamical equation.')
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
