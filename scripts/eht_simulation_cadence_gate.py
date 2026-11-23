"""Convert published simulation cadence to the target's physical time units."""
import hashlib
import json
from pathlib import Path
from astropy.constants import G, M_sun, c
from astropy import units as u

out=Path('data/derived/eht-simulation-cadence-v1')
out.mkdir(exist_ok=False)
tg=(G*(6.5e9*M_sun)/c**3).to_value(u.hour)
record=json.loads(Path('data/raw/eht-simulation-source-gate-v1/mad094.json').read_text())
report=dict(assumed_mass_solar=6.5e9,gravitational_time_hours=tg,
    cooling_paper_cadence_tg=10,cooling_paper_cadence_hours=10*tg,
    cooling_paper_cadence_days=10*tg/24,
    uniform_sampling_nyquist_period_days=20*tg/24,
    one_hour_in_tg=1/tg,illinois_mad094_inventory_count=len(record),
    illinois_example=record[0],
    conclusions=['Published cooling-image cadence does not directly resolve hourly variation.',
                 'Uniform 10tg samples cannot Nyquist-resolve a 4.8day sinusoid at this mass.',
                 'Interpolation or a theoretical prior is not measurement of missing fast variability.',
                 'Illinois cadence and HDF5 contents not verified; no fluid payload downloaded.'],
    runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
assert report['cooling_paper_cadence_hours']>80
assert report['uniform_sampling_nyquist_period_days']>4.8
(out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
