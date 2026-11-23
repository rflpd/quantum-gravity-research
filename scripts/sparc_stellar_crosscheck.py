"""Cross-rule audit and one-component expansion without dropping bulges."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table
from scripts.sparc_adaptive_stellar import stellar_integral
from scripts.sparc_amplitude_quadrature import integrate_order
from scripts.sparc_angle_prior_audit import PhysicalAnglePrior


def main():
    root=Path(__file__).resolve().parents[1]
    raw=root/'data/raw/sparc-source-gate-v1'
    receipts=json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest()==r['sha256']
    sample_path=root/'data/derived/sparc-local-sample-v1/sample.json'
    sample=json.loads(sample_path.read_text())
    names=['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff','SBeff',
           'Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog=Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    results=[]
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('NGC2403','NGC5055','UGC07089'):
            member=next(r for r in sample['membership'] if r['galaxy']==name)
            data=np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            assert not np.any(data[:,5]!=0)
            row=catalog[catalog['Galaxy']==name][0]
            meta=[float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
            fixed=[integrate_order(data,meta,n,128,512,prior_factory=PhysicalAnglePrior)
                   for n in (512,1024,2048)]
            adaptive=[stellar_integral(data,meta,*settings) for settings in
                      ((32,64,256),(48,128,512))]
            cross=abs(fixed[-1]['log_integral']-adaptive[-1]['log_integral'])
            fixed_change=abs(fixed[-1]['log_integral']-fixed[-2]['log_integral'])
            adaptive_change=abs(adaptive[-1]['log_integral']-adaptive[-2]['log_integral'])
            passed=bool(max(cross,fixed_change,adaptive_change)<.01 and
                        adaptive[-1]['estimated_relative_error']<1e-6 and
                        adaptive[-1]['log_relative_tail_bound']<np.log(1e-6))
            result=dict(galaxy=name,fixed=fixed,adaptive=adaptive,cross_difference=cross,
                        fixed_change=fixed_change,adaptive_change=adaptive_change,passed=passed)
            results.append(result)
            print(json.dumps({k:v for k,v in result.items() if k not in ('fixed','adaptive')}),flush=True)
    out=root/'data/derived/sparc-stellar-crosscheck-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(inputs=receipts,
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
        shared_inner_rule='Physical-angle512, amplitude128 for high-resolution cross-rule comparison',
        limitations='Different outer rules, shared forward model and inner amplitude integration',
        galaxies=results),indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()
