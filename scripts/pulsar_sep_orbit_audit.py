"""Audit the bounded paired-stepper diagnostic, not the physical model."""
import json
from decimal import Decimal, localcontext
from pulsar_sep_phase_replay import hexdecimal
from pulsar_sep_stage import ROOT, digest

OUT = ROOT / 'data/derived/pulsar-sep-orbit-compare-v1'


def audit():
    receipt = json.loads((OUT / 'checks.json').read_text())
    if receipt['status'] != 'CAPTURED_IDENTICAL':
        raise ValueError('Baseline changed')
    for name, sha in receipt['outputs'].items():
        if digest(OUT / name) != sha:
            raise ValueError('Artifact changed: ' + name)
    lines = (OUT / 'orbit.tsv').read_text().splitlines()
    metadata = dict(item.split('=') for item in lines[0][2:].split())
    if len(lines) != 290:
        raise ValueError('Expected 16 epochs with 18 components')
    maxima = [Decimal(0), Decimal(0)]
    with localcontext() as ctx:
        ctx.prec = 100
        length = hexdecimal(metadata['length_m'])
        timescale = hexdecimal(metadata['timescale_s'])
        if length <= 0 or timescale <= 0:
            raise ValueError('Invalid units')
        for index, line in enumerate(lines[2:]):
            epoch, component, time, bs, rk, reported = line.split()
            epoch, component = int(epoch), int(component)
            if (epoch, component) != (index // 18 + 1, index % 18):
                raise ValueError('Unexpected ordering')
            physical_time = hexdecimal(time) * timescale
            if abs(physical_time - Decimal(epoch * 5400)) > Decimal('1e-12'):
                raise ValueError('Wrong epoch')
            group = int(component >= 9)
            scale = length if group == 0 else length / timescale
            difference = (hexdecimal(rk) - hexdecimal(bs)) * scale
            if abs(difference - Decimal(reported)) > max(abs(difference), Decimal('1e-30')) * Decimal('1e-17'):
                raise ValueError('Unit conversion mismatch')
            maxima[group] = max(maxima[group], abs(difference))
    return dict(epochs=16, duration_days=1, max_coordinate_difference_m=str(maxima[0]),
                max_velocity_component_difference_m_s=str(maxima[1]),
                max_coordinate_light_time_ns=str(maxima[0] / Decimal(299792458) * Decimal('1e9')),
                baseline_bytes_identical=True, shared_force_law=True,
                global_orbit_error_bound=False, physical_model_validated=False)


if __name__ == '__main__':
    result = audit()
    with (OUT / 'comparison.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
