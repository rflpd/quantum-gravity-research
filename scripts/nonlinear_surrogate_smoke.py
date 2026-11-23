"""Real LAL surrogate smoke test, not the custom plugin or event inference."""
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ['LAL_DATA_PATH'] = str(ROOT / 'data/raw/nonlinear-surrogate-v1')

import lal
import lalsimulation as ls
from lalsimulation.nrfits import eval_nrfit
import numpy as np


def waveform():
    modes = ls.SimInspiralChooseTDModes(
        0., 1/4096, 35*lal.MSUN_SI, 30*lal.MSUN_SI,
        0., 0., .1, 0., 0., -.1, 20., 20.,
        400e6*lal.PC_SI, lal.CreateDict(), 4, ls.NRSur7dq4)
    result = {}
    while modes is not None:
        data = np.array(modes.mode.data.data, copy=True)
        assert np.isfinite(data).all()
        result[f'{modes.l},{modes.m}'] = dict(points=len(data),
            epoch=float(modes.mode.epoch), peak=float(np.max(np.abs(data))),
            sha256=hashlib.sha256(data.tobytes()).hexdigest())
        modes = modes.next
    assert result['2,2']['peak'] > 0 and result['4,4']['peak'] > 0
    return result


def main():
    receipt = json.loads((ROOT / 'data/raw/nonlinear-surrogate-v1/receipt.json').read_text())
    assert receipt['status'] == 'COMPLETE'
    for row in receipt['files']:
        with (ROOT / 'data/raw/nonlinear-surrogate-v1' / row['path']).open('rb') as f:
            assert hashlib.file_digest(f, 'sha256').hexdigest() == row['sha256']
    first, second = waveform(), waveform()
    assert first == second
    remnant = eval_nrfit(35*lal.MSUN_SI, 30*lal.MSUN_SI, [0,0,.1], [0,0,-.1],
                        'NRSur7dq4Remnant', ['FinalMass','FinalSpin'], f_ref=20.)
    mass = float(np.asarray(remnant['FinalMass']).item()/lal.MSUN_SI)
    spin = float(np.linalg.norm(remnant['FinalSpin']))
    assert 0 < mass < 65 and 0 <= spin < 1
    report = dict(scope='Fixed synthetic binary, real LAL surrogate; not custom-plugin validation',
        versions={p: importlib.metadata.version(p) for p in ['numpy','lalsuite']},
        parameters=dict(mass1_solar=35, mass2_solar=30, spin1z=.1, spin2z=-.1,
                        distance_Mpc=400, f_min_Hz=20, f_ref_Hz=20, sample_rate_Hz=4096),
        modes=first, repeated_waveform_exact=True, remnant_mass_solar=mass,
        remnant_spin_norm=spin)
    target = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/surrogate_smoke.json'
    if target.exists():
        assert json.loads(target.read_text()) == report
        print('Exact surrogate replay PASS')
    else:
        target.write_text(json.dumps(report, indent=2)+'\n')
    print('Modes:', len(first), 'remnant mass:', mass, 'spin:', spin)


if __name__ == '__main__':
    main()
