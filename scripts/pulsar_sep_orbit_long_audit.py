"""Audit paired full-span orbit checkpoints without claiming a timing fit."""
import json
from decimal import Decimal, localcontext
from pulsar_sep_phase_replay import hexdecimal
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/derived/pulsar-sep-orbit-long-v1'


def analyze(lines, initial_lines):
    metadata = dict(item.split('=') for item in lines[0][2:].split())
    initial = dict(line.split() for line in initial_lines)
    if len(initial) != 72 or len(lines) != 2306:
        raise ValueError('Unexpected capture shape')
    results = []
    with localcontext() as ctx:
        ctx.prec = 100
        length = hexdecimal(metadata['length_m'])
        timescale = hexdecimal(metadata['timescale_s'])
        if length <= 0 or timescale <= 0:
            raise ValueError('Invalid physical scales')
        for field, other in [('length', 'length_m'), ('timescale', 'timescale_s'),
                             ('tolerance', 'tolerance'), ('dt0', 'dt0')]:
            if hexdecimal(initial[field]) != hexdecimal(metadata[other]):
                raise ValueError('Initial metadata mismatch')
        for value in initial.values():
            if not hexdecimal(value).is_finite():
                raise ValueError('Nonfinite initial condition')
        for group_index, direction in enumerate([-1, 1]):
            extent = hexdecimal(metadata['negative_extent' if direction < 0 else 'positive_extent'])
            if extent <= 0:
                raise ValueError('Invalid extent')
            max_position = Decimal(0)
            max_velocity = Decimal(0)
            max_pulsar_norm = Decimal(0)
            endpoint_norm = None
            for epoch in range(1, 65):
                pulsar = []
                for component in range(18):
                    index = 2 + group_index * 1152 + (epoch - 1) * 18 + component
                    d, e, c, time, bs, rk, reported = lines[index].split()
                    if (int(d), int(e), int(c)) != (direction, epoch, component):
                        raise ValueError('Checkpoint ordering mismatch')
                    expected_time = extent * epoch * direction / 64
                    if abs(hexdecimal(time) - expected_time) > abs(expected_time) * Decimal('2e-19'):
                        raise ValueError('Checkpoint time mismatch')
                    scale = length if component < 9 else length / timescale
                    difference = (hexdecimal(rk) - hexdecimal(bs)) * scale
                    if not difference.is_finite():
                        raise ValueError('Nonfinite state difference')
                    if abs(difference - Decimal(reported)) > max(abs(difference), Decimal('1e-30')) * Decimal('1e-17'):
                        raise ValueError('Unit conversion mismatch')
                    if component < 9:
                        max_position = max(max_position, abs(difference))
                    else:
                        max_velocity = max(max_velocity, abs(difference))
                    if component < 3:
                        pulsar.append(difference)
                endpoint_norm = sum(x*x for x in pulsar).sqrt()
                max_pulsar_norm = max(max_pulsar_norm, endpoint_norm)
            results.append(dict(direction=direction, extent_days=str(extent * timescale / 86400),
                                max_position_component_m=str(max_position),
                                max_velocity_component_m_s=str(max_velocity),
                                max_pulsar_position_norm_m=str(max_pulsar_norm),
                                endpoint_pulsar_position_norm_m=str(endpoint_norm),
                                max_pulsar_norm_over_c_ns=str(max_pulsar_norm / 299792458 * Decimal('1e9'))))
    return dict(checkpoints=128, directions=results, shared_force_law=True,
                timing_residual_difference_computed=False, global_error_bound=False,
                discovery=False)


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'CAPTURED_IDENTICAL':
        raise ValueError('Instrumented baseline differs')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Artifact changed: ' + name)
    result = analyze((OUT / 'orbit.tsv').read_text().splitlines(),
                     (OUT / 'initial.tsv').read_text().splitlines())
    result['baseline_bytes_identical'] = True
    return result


if __name__ == '__main__':
    result = audit()
    with (OUT / 'comparison.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
