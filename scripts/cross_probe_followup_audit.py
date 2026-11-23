"""Independent distance/precision implementation and source-compatibility audit."""
import gzip
import io
import json
from pathlib import Path

import astropy
from astropy.cosmology import FlatLambdaCDM
import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh
from scipy.optimize import minimize_scalar

import cross_probe_analysis as previous
from cross_probe_fetch import ROOT, RAW, sha
from cross_probe_followup_sources import payload, INDEX


def precision_projection(cov):
    inv=np.linalg.inv(cov)
    u=inv@np.ones(len(cov))
    return inv-np.outer(u,u)/u.sum()


def astropy_magnitudes(z,zhel,om):
    cosmology=FlatLambdaCDM(H0=70,Om0=om,Tcmb0=0)
    da=cosmology.angular_diameter_distance(z).value
    return 5*np.log10((1+z)*(1+zhel)*da)+25


def main():
    out=ROOT/'data/derived/cross-probe-followup-audit-v1'
    if out.exists():
        raise RuntimeError('Preserve previous audit output')
    out.mkdir(parents=True)
    previous.verify_sources()
    table=np.genfromtxt(gzip.open(RAW/'sn_table.gz'),names=True,dtype=None,encoding='utf-8')
    mask=table['zHD']>.01
    data=table[mask]
    cov=previous.covariance('sn_full')[np.ix_(mask,mask)]
    p=precision_projection(cov)
    def chi(om):
        # Centering by a constant improves rounding; P removes it analytically.
        r=data['m_b_corr']-astropy_magnitudes(data['zHD'],data['zHEL'],om)+19
        return float(r@p@r)
    old=previous.OffsetGaussian(cov)
    grid=[]
    for om in [.25,.30,.331575777,.334,.40]:
        reference=old.score(data['m_b_corr']-previous.sn_shape(data['zHD'],data['zHEL'],om))['chi2']
        grid.append(dict(om=om,astropy_precision_chi2=chi(om),v1_chi2=reference,difference=chi(om)-reference))
    fit=minimize_scalar(chi,bounds=(.1,.5),method='bounded',options={'xatol':1e-10})
    likelihood=lambda om:np.exp(-.5*(chi(om)-fit.fun))
    norm=quad(likelihood,.1,.9,epsabs=1e-9)[0]
    mean=quad(lambda om:om*likelihood(om),.1,.9,epsabs=1e-9)[0]/norm
    variance=quad(lambda om:(om-mean)**2*likelihood(om),.1,.9,epsabs=1e-9)[0]/norm
    chain_text=gzip.decompress(payload('sn_chain')).decode()
    chain=np.loadtxt(io.StringIO(chain_text))
    summaries=[]
    for burn in [0,.2,.5]:
        samples=chain[int(len(chain)*burn):]
        summaries.append(dict(discard_fraction=burn,rows=len(samples),mean_om=float(samples[:,0].mean()),
            std_om=float(samples[:,0].std()),median_om=float(np.median(samples[:,0])),
            mean_h=float(samples[:,1].mean()),best_post_om=float(samples[np.argmax(samples[:,-1]),0])))
    (out/'original_chain_header.txt').write_text('\n'.join(l for l in chain_text.splitlines() if l.startswith('#'))+'\n')
    checks={}
    stat=previous.covariance('sn_stat')[np.ix_(mask,mask)]
    calib=previous.covariance('sn_calib')[np.ix_(mask,mask)]
    for name,matrix in [('calib_minus_stat',calib-stat),('full_minus_stat',cov-stat)]:
        eig,vec=eigh(matrix,subset_by_index=(0,0))
        indices=np.argsort(abs(vec[:,0]))[-8:][::-1]
        checks[name]=dict(min_eigenvalue=float(eig[0]),min_diagonal=float(np.diag(matrix).min()),
            n_negative_diagonal=int(np.sum(np.diag(matrix)<0)),
            largest_negative_mode_entries=[dict(selected_index=int(i),CID=str(data['CID'][i]),
                IDSURVEY=int(data['IDSURVEY'][i]),coefficient=float(vec[i,0])) for i in indices])
    histories={name:[dict(commit=x['sha'],message=x['commit']['message'],date=x['commit']['author']['date'])
                for x in json.loads(payload(name))] for name in ['sn_stat_history','sn_calib_history']}
    best_old=json.loads((ROOT/'data/derived/cross-probe-v1-final/baseline_validation.json').read_text())['sn_om']
    result=dict(status='INDEPENDENT_IMPLEMENTATION_PASS_CALIBRATION_UNRESOLVED',
        astropy_version=astropy.__version__,grid=grid,optimum_om=float(fit.x),optimum_chi2=float(fit.fun),
        maximum_grid_chi2_difference=max(abs(r['difference']) for r in grid),
        optimum_difference_from_v1=float(fit.x-best_old),
        independent_implementation_pass=bool(fit.success and max(abs(r['difference']) for r in grid)<1e-6
                                            and abs(fit.x-best_old)<1e-5),
        flat_om_prior_bounds=[.1,.9],massless_low_z_posterior_mean=mean,
        massless_low_z_posterior_sd=float(np.sqrt(variance)),published_chain_summaries=summaries,
        chain_qualification='Diagnostic row summaries; not independent samples or a chain convergence certificate.',
        original_chain_model='CAMB thermal; omnuh2=.00083, massive_nu=3, massless_nu=.046; h and M sampled.',
        calibration_diagnostics=checks,history=histories,
        calibration_decision='No compatible additive CALIB covariance established. Do not modify v1 covariance.',
        source_receipt_sha256=sha(INDEX.read_bytes()),code_sha256=sha(Path(__file__).read_bytes()))
    previous.atomic_json(out/'result.json',result)
    (out/'audit_executed.py').write_bytes(Path(__file__).read_bytes())
    print(json.dumps(result,indent=2),flush=True)


if __name__=='__main__':
    main()
