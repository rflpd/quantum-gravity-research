"""Static check of the pinned example's documented basis contract, not execution."""
import hashlib
import json
import re
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    folder = root/'data/raw/nusquids-contract-v1'
    receipt = json.loads((folder/'receipts.json').read_text())
    for row in receipt['sources']:
        if hashlib.sha256((folder/row['name']).read_bytes()).hexdigest()!=row['sha256']:
            raise ValueError('Pinned source mismatch')
    source = (folder/'nuSQUIDSDecoh.cpp').read_text()
    block = source.split('else if(numneu == 3) {', 1)[1].split('}', 1)[0]
    mapping = {int(a): int(b) for a,b in re.findall(r'if\(i == (\d)\)\s+return (\d);', block)}
    if set(mapping)!=set(range(9)) or set(mapping.values())!=set(range(9)):
        raise ValueError('Expected complete SU3 permutation')
    preset = source.split('case RandomizePhase:', 1)[1].split('case RandomizeState:', 1)[0]
    actual_zeros = sorted(map(int, re.findall(r'dmat\[(\d)\] = 0', preset)))
    if 'Set_DecoherenceGammaMatrixDiagonal(dmat,false);' not in source:
        raise ValueError('Preset convention changed; audit required')
    expected_zeros = sorted(mapping[i] for i in (0,3,8))
    phase_expected = [0 if i in expected_zeros else 1 for i in range(9)]
    phase_actual = [0 if i in actual_zeros else 1 for i in range(9)]
    # Isotropic state randomization is unchanged by any generator permutation.
    state = [0]+[1]*8
    converted_state = [None]*9
    for i,j in mapping.items():
        converted_state[j] = state[i]
    assert state==converted_state
    report = dict(commit=receipt['commit'], standard_to_native=mapping,
        expected_native_phase_diagonal=phase_expected, preset_native_phase_diagonal=phase_actual,
        differing_native_indices=[i for i in range(9) if phase_expected[i]!=phase_actual[i]],
        state_permutation_control_passed=True, phase_preset_matches_documented_mapping=phase_expected==phase_actual,
        scope='Static contract mismatch; SQuIDS dependency convention and compiled dynamics not independently verified.',
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        source_sha256=hashlib.sha256(source.encode()).hexdigest())
    out = root/'data/derived/nusquids-basis-contract-v1'
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
