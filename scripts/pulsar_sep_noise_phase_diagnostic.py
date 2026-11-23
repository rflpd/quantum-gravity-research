"""Exact sinusoidal delay-domain control, not a timing-model derivative."""
import json
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_nuisance_audit import screen, PROTOCOL, SOURCE

OUT = ROOT / 'data/derived/pulsar-sep-noise-phase-diagnostic-v1'


def phase_delta(theta, amplitude, shift):
    # Stable sine difference avoids subtracting nearly equal delay values.
    return 2*amplitude*np.sin(shift/2)*np.cos(theta+shift/2)


def calculate():
    protocol = json.loads(PROTOCOL.read_text())
    table_path = SOURCE / 'zero/residuals.tsv'
    table = np.genfromtxt(table_path, names=True, dtype=np.longdouble)
    p = {r['name']: np.longdouble(r['serialized_value']) for r in protocol['parameters']}
    scale = next(np.longdouble(r['native_scale']) for r in protocol['parameters'] if r['name'] == 'quadrupole7')
    theta = 3*table['bat_minus_reference_days']*p['quadrupole1']+p['quadrupole7']
    amplitude = p['quadrupole2']/3**p['quadrupole8']
    weights = 1/table['error_us']**2
    weights /= weights.sum()

    def center(x):
        return x-np.sum(weights*x)

    steps = protocol['relative_steps']
    plus = [center(phase_delta(theta, amplitude, scale*h)) for h in steps]
    minus = [center(phase_delta(theta, amplitude, -scale*h)) for h in steps]
    diagnostic = screen(plus, minus, np.zeros_like(theta), table['error_us'], steps, protocol)
    analytic = center(amplitude*scale*np.cos(theta))
    errors = [float(np.linalg.norm(((a-b)/(2*h)-analytic)/table['error_us'])/
                    np.linalg.norm(analytic/table['error_us'])) for a,b,h in zip(plus,minus,steps)]
    paths = [PROTOCOL, table_path, Path(__file__), ROOT / '.tools/pulsar-nutimo-v1/Fittriple-compute.cpp', ROOT / '.tools/pulsar-nutimo-v1/Parameters.cpp']
    return dict(status='DELAY_DOMAIN_DIAGNOSTIC_ONLY', parameter='quadrupole7',
                phase_scale_radians=float(scale), third_harmonic_amplitude_us=float(amplitude),
                delay_screen=diagnostic, central_secant_relative_error_vs_analytic=errors,
                full_residual_derivative=False, qualifies_failed_timing_column=False,
                approximation='Uses saved double BATs and normalized inverse-error weights; omits phase conversion and emission-time arithmetic.',
                hashes={str(p.relative_to(ROOT)):digest(p) for p in paths})


if __name__ == '__main__':
    if OUT.exists():
        raise FileExistsError('Preserve diagnostic')
    result = calculate()
    OUT.mkdir()
    (OUT/'checks.json').write_text(json.dumps(result, indent=2, allow_nan=False)+'\n')
    print(json.dumps(result, indent=2))
