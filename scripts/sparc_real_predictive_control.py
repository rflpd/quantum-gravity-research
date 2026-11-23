"""Single preselected real-galaxy descriptive check, not a catalogue scan."""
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
    for receipt in receipts:
        assert hashlib.sha256((raw/receipt['name']).read_bytes()).hexdigest() == receipt['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    member = next(r for r in json.loads(sample_path.read_text())['membership']
                  if r['galaxy'] == 'UGC07089')
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',
                         data_start=98,names=names,guess=False)
    row = catalog[catalog['Galaxy']=='UGC07089'][0]
    meta = [float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        data = np.loadtxt(io.BytesIO(archive.read('UGC07089_rotmod.dat')))[member['retained_row_indices']]
    assert np.all(data[:,5] == 0)
    reference_path = root/'data/derived/sparc-angle-repair-v1/results.json'
    reference = next(r for r in json.loads(reference_path.read_text())['galaxies']
                     if r['galaxy']=='UGC07089')['runs'][-1]['log_integral']
    orders = [(64,64,128),(128,128,256),(256,128,512)]
    out = root/'data/derived/sparc-real-predictive-control-v1'
    out.mkdir(exist_ok=False)
    paths = [sample_path,reference_path,Path(__file__),
             root/'scripts/sparc_amplitude_quadrature.py',
             root/'scripts/sparc_angle_prior_audit.py',
             root/'scripts/sparc_predictive_statistic.py',
             root/'docs/sparc_predictive_protocol_20260925.md']
    design = dict(galaxy='UGC07089',data=data.tolist(),metadata=meta,orders=orders,
                  membership=member,source_receipts=receipts,
                  hashes={str(p.relative_to(root)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  gates=dict(log_integrals=.01,probability=.001,reference=.01),
                  limits='One preselected descriptive control; no ranking, sigma or discovery inference')
    (out/'design.json').write_text(json.dumps(design,indent=2)+'\n')
    runs = [integrate_order(data,meta,*order,prior_factory=PhysicalAnglePrior,predictive=True)
            for order in orders]
    changes = [{key:abs(b[key]-a[key]) for key in ('log_integral','log_numerator','probability')}
               for a,b in zip(runs,runs[1:])]
    difference = abs(runs[-1]['log_integral']-reference)
    passed = difference < .01 and all(r['log_integral']<.01 and r['log_numerator']<.01
                                      and r['probability']<.001 for r in changes)
    result = dict(galaxy='UGC07089',points=len(data),runs=runs,changes=changes,
                  reference_log_integral=reference,reference_difference=difference,passed=bool(passed))
    (out/'results.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
