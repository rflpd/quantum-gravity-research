"""Fixed-binary runtime controls, not event inference or evidence estimation."""
from datetime import datetime, timezone
import hashlib
import importlib.metadata as metadata
import io
import json
import os
from pathlib import Path
import pickle

ROOT = Path(__file__).resolve().parents[1]
os.environ['LAL_DATA_PATH'] = str(ROOT / 'data/raw/nonlinear-surrogate-v1')
import numpy as np


class NumericUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        allowed = {('numpy', 'ndarray'): np.ndarray, ('numpy', 'dtype'): np.dtype,
                   ('numpy.core.multiarray', '_reconstruct'): np._core.multiarray._reconstruct,
                   ('numpy._core.multiarray', '_reconstruct'): np._core.multiarray._reconstruct}
        if (module, name) not in allowed:
            raise ValueError(f'Unexpected pickle global {module}.{name}')
        return allowed[module, name]


def main():
    dist = metadata.distribution('tgr')
    receipt = json.loads((ROOT / 'data/raw/nonlinear-coupling-v1/receipt.json').read_text())
    for row in receipt['files']:
        data = Path(dist.locate_file('tgr/data/'+row['path'])).read_bytes()
        assert hashlib.sha256(data).hexdigest() == row['sha256']
        stream = io.BytesIO(data)
        assert np.lib.format.read_magic(stream) == (1, 0)
        np.lib.format.read_array_header_1_0(stream)
        decoded = NumericUnpickler(stream).load().item()
        assert isinstance(decoded, dict) and 'spin' in decoded
        assert all(isinstance(v, np.ndarray) and not v.dtype.hasobject and np.isfinite(v).all()
                   for v in decoded.values())

    import lal
    import tgr.nrsurqnm as plugin
    from pycbc.waveform import get_td_waveform, get_td_waveform_modes
    expected = (ROOT / 'data/raw/nonlinear-ringdown-source-v1/plugin/tgr/nrsurqnm.py').read_bytes()
    assert Path(plugin.__file__).read_bytes() == expected
    params = dict(approximant='NRSur7dq4_remove_qqnm', mass1=35., mass2=30.,
        spin1x=0., spin1y=0., spin1z=.1, spin2x=0., spin2y=0., spin2z=-.1,
        distance=400., inclination=.5, coa_phase=0., delta_t=1/4096, f_lower=20., f_ref=20.,
        mode22='220 221 222 223', mode22_omitted='224',
        mode_quadratic='220220 220221 221221 220222 221222 222222 220223 221223 222223 223223',
        toffset=.001, parent_fit_draw='gaussian', parent_fit_grid_mf='6 7 8 9 10')

    def evaluate(**extra):
        hp, hc = get_td_waveform(**(params | extra))
        result = hp.numpy()-1j*hc.numpy()
        assert np.isfinite(result).all()
        return hp.sample_times.numpy(), result

    t, seeded = evaluate(seed=42)
    t2, seeded_again = evaluate(seed=42)
    assert np.array_equal(t, t2) and np.array_equal(seeded, seeded_again)
    _, zero = evaluate(quadratic_tgr=0.)
    _, zero_again = evaluate(quadratic_tgr=0.)
    assert np.array_equal(zero, zero_again)
    mask = (t > .001+2/4096) & (t < t[-1]-2/4096)
    scale = np.linalg.norm(zero[mask])
    assert scale > 0
    trials = [evaluate()[1] for _ in range(4)]
    differences = [float(np.linalg.norm((trial-trials[0])[mask])/scale) for trial in trials[1:]]
    assert all(v > 0 for v in differences)

    modes_params = {k: v for k, v in params.items() if k in
                    ['mass1','mass2','spin1x','spin1y','spin1z','spin2x','spin2y','spin2z',
                     'distance','delta_t','f_lower','f_ref']}
    modes = get_td_waveform_modes(approximant='NRSur7dq4', **modes_params)
    full = sum((re+1j*im)*lal.SpinWeightedSphericalHarmonic(.5, np.pi/2, -2, l, m)
               for (l, m), (re, im) in modes.items())
    assert np.array_equal(full.sample_times.numpy(), t)
    baseline_error = float(np.linalg.norm((zero-full.numpy())[mask])/scale)
    result = dict(scope='Synthetic fixed binary; no detector noise, likelihood, or published-run inference',
        parameters=params, versions={p: metadata.version(p) for p in ['numpy','scipy','lalsuite','pycbc','tgr']},
        plugin_sha256=hashlib.sha256(expected).hexdigest(),
        seeded_exact=True, amplitude_zero_exact=True,
        seeded_waveform_sha256=hashlib.sha256(seeded.tobytes()).hexdigest(),
        zero_baseline_relative_error=baseline_error, zero_baseline_pass=baseline_error < 1e-10,
        random_pair_relative_norms=differences, normalization='post-start GR polarization L2 norm, unwhitened',
        samples=len(t), compared_samples=int(mask.sum()))
    dest = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1'
    name = 'plugin_runtime_'+datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')+'.json'
    (dest / name).write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
