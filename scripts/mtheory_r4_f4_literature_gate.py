"""Record whether the cited literature is sufficient for F4-dependent R4 work."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/'data/derived/mtheory-r4-f4-literature-gate-v1/report.json'
PROTOCOL = ROOT/'docs/mtheory_r4_f4_literature_protocol.json'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--verify', action='store_true')
    args = parser.parse_args()
    protocol = json.loads(PROTOCOL.read_text())
    sources = protocol['sources']
    assert len(sources) == 6
    assert all(item['url'].startswith('https://arxiv.org/abs/')
               for item in sources)
    evidence = protocol['evidence']
    assert evidence['derivative_F_sectors_available']
    assert evidence['r4_local_susy_two_parameter_structure']
    assert evidence['r4_bosonic_type_iia_match']
    assert not evidence['r4_form_dependent_completion_shown']
    assert evidence['linearized_R2F2_combinations_displayed']
    assert evidence['partial_R3F2_basis_available']
    assert evidence['partial_R3F2_term_count'] == 30
    assert not evidence['R3F2_coefficients_complete']
    assert not evidence['R3F2_F2_cancellation_complete']
    assert evidence['four_point_amplitude_ambiguities_remain']
    assert evidence['no_derivative_R3F2_requires_higher_point']
    assert not evidence['form_graviton_covariantization_resolved']
    assert not evidence['complete_F4_dependent_metric_action_available_for_current_use']
    result = dict(
        passed=True,
        sources=sources,
        evidence=evidence,
        decision=dict(
            faithful_F4_dependent_implementation_ready=False,
            guessed_coefficients_prohibited=True,
            next_valid_gate='Select a sourced R3F2 basis or derive the required higher-point amplitude and metric variation before adding F4-dependent terms.'
        ),
        caveats=[
            'This is a provenance and scope gate, not a derivation of the missing action.',
            'The cited papers constrain different sectors and do not by themselves provide a complete nonlinear bosonic 11D action.',
            'The existing R4 shape result remains valid only within its stated on-shell field-redefinition representative.'
        ],
        hashes={str(path.relative_to(ROOT)): hashlib.sha256(path.read_bytes()).hexdigest()
                for path in (Path(__file__), PROTOCOL)},
        scope='Literature sufficiency gate; no new dynamical equation.'
    )
    if args.verify:
        assert json.loads(OUT.read_text()) == result
    else:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        with OUT.open('w') as stream:
            json.dump(result, stream, indent=2)
            stream.write('\n')
    print(json.dumps(result, indent=2), flush=True)


if __name__ == '__main__':
    main()
