"""Inspect one non-overlapping sample; no source detection or fitted limit."""
import json
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from astropy.io import fits


def main():
    rows = []
    duplicate_versions = []
    with ZipFile('data/raw/magic-dl3-v03-v1/magic_dl3_pdr1.zip') as archive:
        for name in archive.namelist():
            if not name.endswith('.fits'):
                continue
            selected = '/dark/single_offset/' in name
            if not selected and '05032065' not in name:
                continue
            with fits.open(BytesIO(archive.read(name))) as h:
                ev, gti, area = h['EVENTS'], h['GTI'], h['EFFECTIVE AREA']
                energy, time = ev.data['ENERGY'], ev.data['TIME']
                assert ev.columns['ENERGY'].unit == 'TeV'
                assert np.all(np.isfinite(energy) & (energy > 0))
                inside = np.zeros(len(time), dtype=bool)
                for start, stop in zip(gti.data['START'], gti.data['STOP']):
                    inside |= (time >= start) & (time <= stop)
                row = dict(file=name, obs_id=int(ev.header['OBS_ID']), events=len(time),
                           events_outside_gti=int((~inside).sum()),
                           gti_start=gti.data['START'].tolist(), gti_stop=gti.data['STOP'].tolist(),
                           max_reco_TeV=float(energy.max()),
                           above_100_TeV=int((energy > 100).sum()),
                           irf_max_true_TeV=float(area.data['ENERG_HI'].max()),
                           angular_cut_max_reco_TeV=float(h['RAD_MAX'].data['ENERG_HI'].max()),
                           lo_thres=area.header.get('LO_THRES'),
                           time_reference={k:ev.header.get(k) for k in ('MJDREFI','MJDREFF','TIMESYS','TIMEUNIT')})
                if selected:
                    rows.append(row)
                if row['obs_id'] == 5032065:
                    duplicate_versions.append(row)
    assert len({r['obs_id'] for r in rows}) == len(rows)
    report = dict(sample='dark/single_offset only', observations=len(rows),
                  events=sum(r['events'] for r in rows),
                  events_outside_gti=sum(r['events_outside_gti'] for r in rows),
                  max_reco_TeV=max(r['max_reco_TeV'] for r in rows),
                  irf_max_true_TeV=sorted({r['irf_max_true_TeV'] for r in rows}),
                  angular_cut_max_reco_TeV=sorted({r['angular_cut_max_reco_TeV'] for r in rows}),
                  rows=rows, duplicate_versions=duplicate_versions,
                  scope='All event candidates include background; no source selection or limit')
    out = Path('data/derived/magic-energy-gate-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k:v for k,v in report.items() if k != 'rows'}, indent=2))


if __name__ == '__main__':
    main()
