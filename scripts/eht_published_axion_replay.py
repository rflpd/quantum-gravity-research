"""Reproduce pinned author calculation; not a new observational limit."""
import ast
import hashlib
import json
import os
from pathlib import Path
import numpy as np
from scipy.interpolate import RectBivariateSpline
import scipy.interpolate as si


def main():
    root=Path('data/raw/eht-published-axion-v1').resolve()
    out=Path('data/derived/eht-published-axion-replay-v2').resolve()
    out.mkdir(exist_ok=False)
    receipt=json.loads((root/'receipts.json').read_text())
    for row in receipt['files']:
        assert 'error' not in row
        assert hashlib.sha256((root/row['path']).read_bytes()).hexdigest()==row['sha256']
    raw=np.load(root/'v03_alpha_func_phi.npy',allow_pickle=False)
    assert raw.shape==(35,2,100) and np.isfinite(raw).all()
    alphas=np.linspace(.1,.45,100)
    phases=np.arange(80)*2*np.pi/80
    coupling=np.logspace(np.log10(1/137),3,90)
    grid=np.arange(10,45)*.01
    az=np.linspace(0,2*np.pi,100,endpoint=False)
    amp=RectBivariateSpline(grid,az,raw[:,1,:])
    delay=RectBivariateSpline(grid,az,raw[:,0,:])
    sources=['polsolve','DMC','eht-imaging','LPCAL','Themis']
    # Only previously inspected numerical function definitions are executed;
    # notebook imports, plotting, top-level cells and output writes are excluded.
    allowed={'Amp_Delta_grid','waveform','gen_calc_norm_chisq','quantile95','calculate_ul95_with_data'}
    cells=json.loads((root/'FitData.cells.json').read_text())
    definitions=[]
    for cell in cells:
        if cell['type']=='code':
            definitions.extend(n for n in ast.parse(cell['source']).body
                               if isinstance(n,ast.FunctionDef) and n.name in allowed)
    assert {n.name for n in definitions}==allowed
    alpha_mesh,phi_mesh=np.meshgrid(alphas,phases,indexing='ij')
    env=dict(np=np,si=si,raw=raw,alphas=alphas,phis=phases,
             alpha_mesh=alpha_mesh,phi_mesh=phi_mesh,ga=coupling/(2*np.pi))
    exec(compile(ast.Module(body=definitions,type_ignores=[]),'reviewed_author_functions','exec'),env)
    env['iAmp'],env['iDelta']=env['Amp_Delta_grid']()
    reports=[]
    oldcwd=Path.cwd()
    try:
        os.chdir(root)
        for source in sources:
            norm=np.zeros((len(alphas),len(phases)))
            bins=[]
            negative_widths=0
            for label,times in [('5th',(6.,5.)),('11th',(11.,10.))]:
                data=np.loadtxt(root/f'all_data/{source}/{source}_sigma_{label}.csv',delimiter=',').T
                phi=(data[0]-18)/360*2*np.pi
                sigma=data[3]*np.sqrt(2)
                assert np.isfinite(data).all() and (sigma!=0).all()
                negative_widths+=int((sigma<0).sum())
                bins.append(len(phi))
                for i,alpha in enumerate(alphas):
                    angle=np.remainder(phi,2*np.pi)
                    aa=amp.ev(np.full(len(phi),alpha),angle)
                    dd=delay.ev(np.full(len(phi),alpha),angle)
                    freq=alpha/(201160./86400)
                    w=np.sinc(freq*.25)
                    prediction=[-w*aa[None,:]*np.cos(2*np.pi*t*freq+angle[None,:]+dd[None,:]+phases[:,None])
                                for t in times]
                    diff=(prediction[1]-prediction[0])*57.3
                    norm[i]+=np.sum((diff/sigma)**2,axis=1)
            posterior=np.exp(-.5*norm[:,:,None]*(coupling[None,None,:]/(2*np.pi))**2).mean(axis=1)
            cumulative=np.cumsum(posterior,axis=1)
            cumulative/=cumulative[:,-1,None]
            replay=np.array([10**np.interp(.95,p,np.log10(coupling)) for p in cumulative])
            reference=env['calculate_ul95_with_data'](source)
            np.testing.assert_allclose(replay,reference,rtol=2e-12,atol=1e-12)
            np.savetxt(out/(source+'.csv'),np.column_stack([alphas,replay,reference]),delimiter=',',
                       header='alpha,independent_replay_c95,reviewed_author_c95')
            reports.append(dict(source=source,bins_per_pair=bins,negative_width_entries=negative_widths,
                max_relative_difference=float(np.max(np.abs(replay-reference)/reference)),
                c95_range=[float(replay.min()),float(replay.max())],
                selected_alpha_c95=[[float(alphas[i]),float(replay[i])] for i in (0,42,84,99)]))
    finally:
        os.chdir(oldcwd)
    report=dict(commit=receipt['commit'],sources=reports,input_files_verified=len(receipt['files']),
        template_alpha_range=[float(grid[0]),float(grid[-1])],
        notebook_alpha_range=[float(alphas[0]),float(alphas[-1])],
        alpha_grid_points_beyond_template=int((alphas>grid[-1]).sum()),
        assumptions=['Observed day-pair central EVPA differences set to zero, as stated in paper.',
                     'Equal uncorrelated day errors represented by sqrt(2) times selected sigma column.',
                     'Azimuth bins enter diagonal Gaussian likelihood; no supplied full covariance.',
                     'Uniform phase averaging and finite log-uniform coupling grid [1/137,1000].',
                     'Exact discrete cumulative-sum convention retained, not continuous quadrature.',
                     'Two day pairs and saturated cloud template; no calibrated intrinsic drift prior.',
                     'This reproduces released code, not end-to-end published observational inference.'],
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
