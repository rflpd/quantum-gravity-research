"""Three-galaxy fixed-prior repair using physical-angle quadrature."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    sample = json.loads(sample_path.read_text())
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    results=[]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('CamB','UGC08837','UGC07089'):
            member = next(r for r in sample['membership'] if r['galaxy']==name)
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            row = catalog[catalog['Galaxy']==name][0]
            meta = [float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
            runs = [integrate_order(data,meta,*orders,prior_factory=PhysicalAnglePrior)
                    for orders in ((64,64,128),(128,128,256),(256,128,256))]
            changes = [abs(b['log_integral']-a['log_integral']) for a,b in zip(runs,runs[1:])]
            old = json.loads((root/'data/derived/sparc-full-baseline-v1'/(name+'.json')).read_text())
            results.append(dict(galaxy=name,runs=runs,successive_changes=changes,
                refined_gate=bool(max(changes)<.01),
                old_finest=old['joint']['runs'][-1]['log_integral'],
                difference_from_old=runs[-1]['log_integral']-old['joint']['runs'][-1]['log_integral']))
    out=root/'data/derived/sparc-angle-repair-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(inputs=receipts,
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
        prior='Same truncated-normal prior, physical-angle quadrature',
        implementation_hashes={name:hashlib.sha256((root/'scripts'/name).read_bytes()).hexdigest()
                               for name in ('sparc_amplitude_quadrature.py','sparc_angle_prior_audit.py','sparc_angle_repair.py')},
        galaxies=results),indent=2,allow_nan=False)+'\n')
    print(json.dumps(results,indent=2))


if __name__=='__main__':
    main()
