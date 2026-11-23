"""Verify the selected archived SXS pair before decoding waveforms."""
import hashlib
import json
from pathlib import Path
import numpy as np


def main():
    raw = Path('data/raw/direct-wave-sxs-pair-v1')
    rows = []
    for sim, lev, recordpath in (
        ('0305', 6, 'data/raw/direct-wave-sxs-records-v2/0305.json'),
        ('0178', 5, 'data/raw/direct-wave-sxs-0178-v1/record.json'),
    ):
        record = json.loads(Path(recordpath).read_text())
        checksums = {}
        for part in ('metadata.json', 'Strain_N2.json', 'Strain_N2.h5'):
            entry = next(f for f in record['files'] if f['key']==f'Lev{lev}:{part}')
            payload = (raw/f'{sim}_{part}').read_bytes()
            checksum = 'md5:'+hashlib.md5(payload).hexdigest()
            assert checksum == entry['checksum'] and len(payload)==entry['size']
            checksums[part] = checksum
        meta = json.loads((raw/f'{sim}_metadata.json').read_text())
        sidecar = json.loads((raw/f'{sim}_Strain_N2.json').read_text())
        assert checksums['Strain_N2.h5'] == 'md5:'+sidecar['validation']['md5sum']
        rows.append(dict(simulation=sim, level=lev, record_id=record['id'],
                         doi=record['metadata'].get('doi'), checksums=checksums,
                         remnant_mass=meta['remnant_mass'],
                         spin_magnitude=float(np.linalg.norm(meta['remnant_dimensionless_spin'])),
                         reference_mass_sum=meta['reference_mass1']+meta['reference_mass2'],
                         format=sidecar['sxs_format'], n_times=sidecar['validation']['n_times'],
                         data_info=sidecar['data_info'], modifications=sidecar['modifications']))
    out=Path('data/derived/direct-wave-sxs-manifest-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(rows,indent=2)+'\n')
    print(json.dumps([{k:v for k,v in r.items() if k not in ('modifications','checksums','data_info')}
                      for r in rows],indent=2))


if __name__=='__main__':
    main()
