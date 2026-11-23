"""Dimensional check of published decoherence parameters, not a flux fit."""
import hashlib
import json
import math
from pathlib import Path


def main():
    root = Path(__file__).resolve().parents[1]
    out = root/'data/derived/icecube-scale-check-v1'
    out.mkdir(exist_ok=False)
    length_m, hbarc_eVm = 12_742_000., 1.973269804e-7
    rows = []
    for n, gamma in [(0, 1.17e-15), (1, 6.67e-16), (2, 9.48e-18), (3, 1.77e-19)]:
        for energy_TeV in (1., 10.):
            exponent = gamma*energy_TeV**n*length_m/hbarc_eVm
            rows.append(dict(n=n, gamma_at_1TeV_eV=gamma, energy_TeV=energy_TeV,
                             damping_exponent=exponent, damping_factor=math.exp(-exponent)))
    assert math.isclose(rows[0]['damping_exponent'], rows[1]['damping_exponent'])
    assert all(0<r['damping_factor']<=1 for r in rows)
    source = root/'data/raw/icecube-source-gate-v1/decoherence2023v1.pdf'
    report = dict(rows=rows, illustrative_length_m=length_m, hbarc_eVm=hbarc_eVm,
                  interpretation='Single-baseline damping scale at published state-selection limits; not survival probabilities or sensitivity reproduction.',
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
