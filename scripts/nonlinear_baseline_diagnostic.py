"""Attribute the frozen baseline residual without changing its tolerance."""
import hashlib
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ['LAL_DATA_PATH'] = str(ROOT / 'data/raw/nonlinear-surrogate-v1')
import lal
import numpy as np
from pycbc.waveform import get_td_waveform, get_td_waveform_modes


def main():
    reference_path = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/plugin_runtime_20260924T143307734806Z.json'
    ref = json.loads(reference_path.read_text())
    params = ref['parameters']
    hp, hc = get_td_waveform(**(params | dict(quadratic_tgr=0., seed=42)))
    zero = hp.numpy()-1j*hc.numpy()
    t = hp.sample_times.numpy()
    mask = (t > .001+2/4096) & (t < t[-1]-2/4096)
    scale = np.linalg.norm(zero[mask])
    physical = {k: params[k] for k in ['mass1','mass2','spin1x','spin1y','spin1z',
                'spin2x','spin2y','spin2z','distance','delta_t','f_lower','f_ref']}
    explicit = ['22','21','20','33','32','31','30','44','43','42','41','40']
    variants = {}
    projected = {}
    for label, extra in [('default', {}), ('explicit', dict(mode_array=explicit))]:
        modes = get_td_waveform_modes(approximant='NRSur7dq4', **physical, **extra)
        arrays = {lm: (re+1j*im).numpy() for lm, (re, im) in modes.items()}
        assert all(np.array_equal(re.sample_times.numpy(), t) for re, im in modes.values())
        weights = {lm: lal.SpinWeightedSphericalHarmonic(.5, np.pi/2, -2, *lm) for lm in arrays}
        full = sum(arrays[lm]*weights[lm] for lm in arrays)
        mirror = sum(arrays[lm]*weights[lm] for lm in arrays if lm not in [(4,4),(4,-4)])
        mirror += arrays[(4,4)]*weights[(4,4)]+np.conj(arrays[(4,4)])*weights[(4,-4)]
        predicted = (np.conj(arrays[(4,4)])-arrays[(4,-4)])*weights[(4,-4)]
        norm = lambda a: float(np.linalg.norm(a[mask])/scale)
        variants[label] = dict(dtypes=sorted({str(v.dtype) for v in arrays.values()}),
            full_error=norm(zero-full), mirror_error=norm(zero-mirror),
            predicted_mirror_residual=norm(predicted), unexplained_residual=norm(zero-full-predicted),
            algebraic_identity_error=norm(mirror-full-predicted))
        projected[label] = full
    original = variants['default']['full_error']
    assert abs(original-ref['zero_baseline_relative_error']) < 1e-12
    result = dict(reference_sha256=hashlib.sha256(reference_path.read_bytes()).hexdigest(),
        variants=variants, mode_selection_change=float(np.linalg.norm((projected['explicit']-projected['default'])[mask])/scale),
        original_tolerance=1e-10, original_baseline_pass=original < 1e-10,
        scope='Same frozen aligned-spin binary; waveform projection diagnostic only')
    target = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/baseline_diagnostic.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if target.exists():
        assert target.read_text() == encoded
        print('Exact diagnostic replay PASS')
    else:
        target.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
