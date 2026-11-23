"""Physical-angle versus prior-CDF integration of the unchanged amplitude prior."""
import hashlib
import io
import json
from pathlib import Path
import zipfile
import numpy as np
from astropy.table import Table
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import roots_legendre
from scipy.stats import norm, truncnorm
from scripts.sparc_amplitude_quadrature import AmplitudePrior, amplitude_statistics
from scripts.sparc_forward_model import predict_velocity


class PhysicalAnglePrior(AmplitudePrior):
    def __init__(self, meta, order):
        self.d,self.ed,inc,ei = meta
        nodes, weights = roots_legendre(order)
        angles = 45*(nodes+1)
        self.squared = (np.sin(np.deg2rad(angles))/np.sin(np.deg2rad(inc)))**2
        self.weights = 45*weights*truncnorm.pdf(angles,-inc/ei,(90-inc)/ei,loc=inc,scale=ei)


def adaptive_log_density(amplitude, meta, tolerance=1e-9):
    d,ed,inc,ei = meta
    if amplitude <= 0:
        raise ValueError('Positive amplitude required')

    def logkernel(angle):
        squared = (np.sin(np.deg2rad(angle))/np.sin(np.deg2rad(inc)))**2
        distance = d*amplitude**2/squared
        return (truncnorm.logpdf(angle,-inc/ei,(90-inc)/ei,loc=inc,scale=ei)
                +norm.logpdf((distance-d)/ed)-np.log(ed)-norm.logcdf(d/ed)
                +np.log(2*d*amplitude/squared))

    grid = np.linspace(.001,89.999,361)
    values = logkernel(grid)
    best = int(np.argmax(values))
    peak = minimize_scalar(lambda angle: -logkernel(angle), method='bounded',
                           bounds=(grid[max(0,best-1)],grid[min(len(grid)-1,best+1)]))
    scale = max(float(values.max()), float(-peak.fun))
    value,error = quad(lambda angle: np.exp(logkernel(angle)-scale),0.,90.,
                       points=[float(peak.x)],epsabs=tolerance,epsrel=tolerance,limit=200)
    if value <= 0 or not np.isfinite(value):
        raise ValueError('Adaptive integration failed')
    return dict(log_density=float(np.log(value)+scale),
                estimated_relative_error=float(error/value),peak_angle_deg=float(peak.x))


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for r in receipts:
        assert hashlib.sha256((raw/r['name']).read_bytes()).hexdigest() == r['sha256']
    sample_path = root/'data/derived/sparc-local-sample-v1/sample.json'
    sample = json.loads(sample_path.read_text())
    names = ['Galaxy','T','D','e_D','f_D','Inc','e_Inc','L36','e_L36','Reff',
             'SBeff','Rdisk','SBdisk','MHI','RHI','Vflat','e_Vflat','Q','Ref']
    catalog = Table.read(raw/'SPARC_Lelli2016c.mrt',format='ascii.no_header',data_start=98,names=names,guess=False)
    results = []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for name in ('CamB','UGC08837','UGC07089'):
            member = next(r for r in sample['membership'] if r['galaxy']==name)
            data = np.loadtxt(io.BytesIO(archive.read(name+'_rotmod.dat')))[member['retained_row_indices']]
            row = catalog[catalog['Galaxy']==name][0]
            meta = [float(row[k]) for k in ('D','e_D','Inc','e_Inc')]
            shape = predict_velocity(data,1.,meta[2],meta[2])
            center,precision,_ = amplitude_statistics(shape,data[:,1],data[:,2])
            amplitudes = np.unique(np.concatenate((np.linspace(.25,1.5,11),[float(center)])))
            rows = []
            for a in amplitudes:
                adaptive = adaptive_log_density(a,meta)
                tight = adaptive_log_density(a,meta,1e-11)
                record = dict(amplitude=float(a),adaptive=adaptive,
                              adaptive_refinement=abs(adaptive['log_density']-tight['log_density']))
                for key, cls in (('cdf',AmplitudePrior),('angle',PhysicalAnglePrior)):
                    for order in (128,256):
                        density = float(cls(meta,order).density(a))
                        record[key+str(order)] = float(np.log(density)) if density>0 else None
                rows.append(record)
            nominal = next(r for r in rows if r['amplitude']==float(center))
            results.append(dict(galaxy=name,metadata=meta,nominal_amplitude=float(center),
                                nominal_amplitude_width=float(1/np.sqrt(precision)),
                                nominal_density_comparison=nominal,grid=rows))
    out = root/'data/derived/sparc-angle-prior-audit-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(dict(inputs=receipts,
        sample_sha256=hashlib.sha256(sample_path.read_bytes()).hexdigest(),
        galaxies=results),indent=2,allow_nan=False)+'\n')
    for r in results:
        print(json.dumps({k:v for k,v in r.items() if k!='grid'},indent=2))


if __name__ == '__main__':
    main()
