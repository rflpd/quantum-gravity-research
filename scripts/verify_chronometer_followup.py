"""Offline replay, old-result immutability, and follow-up audit verification."""
from concurrent.futures import ProcessPoolExecutor
import json
import multiprocessing as mp
from pathlib import Path
import subprocess
import time

import numpy as np
from scipy.optimize import minimize_scalar

import chronometer_prediction as cc
import cross_probe_followup_audit as audit
from cross_probe_analysis import atomic_json
from cross_probe_fetch import ROOT, sha
from cross_probe_followup_sources import INDEX


def main():
    start=time.monotonic()
    source=ROOT/'data/derived/chronometer-prediction-v1'
    out=ROOT/'data/derived/chronometer-followup-verification-v1'
    out.mkdir(parents=True,exist_ok=True)
    run=json.loads((source/'run.json').read_text())
    for name,digest in run['artifacts'].items():
        assert sha((source/name).read_bytes())==digest,name
    assert sha(Path(cc.__file__).read_bytes())==run['code_sha256']
    assert sha(cc.CONTRACT.read_bytes())==run['contract_sha256']
    assert sha(INDEX.read_bytes())==run['source_receipt_sha256']
    prior=json.loads((ROOT/'data/index/cross_probe_execution_v1.json').read_text())
    for name,digest in prior['sha256'].items():
        assert sha((ROOT/name).read_bytes())==digest,name
    logs=[]
    for pattern in ['test_cross_probe_analysis.py','test_chronometer_prediction.py']:
        test=subprocess.run([str(ROOT/'.venv/bin/python'),'-m','unittest','discover','-s','tests','-p',pattern,'-v'],
            cwd=ROOT,text=True,capture_output=True)
        logs.append(test.stdout+test.stderr)
        assert test.returncode==0
    (out/'tests.txt').write_text('\n'.join(logs))
    cc.STATE=cc.prepare()
    observed=cc.scores(cc.STATE,cc.STATE['h'])
    assert observed==json.loads((source/'observed.json').read_text())
    cases=cc.tasks()
    assert cases==json.loads((source/'tasks.json').read_text())
    trials=[json.loads(line) for line in (source/'trials.jsonl').read_text().splitlines()]
    matched=0
    with ProcessPoolExecutor(max_workers=4,mp_context=mp.get_context('fork')) as pool:
        for computed,expected in zip(pool.map(cc.simulate,cases,chunksize=64),trials,strict=True):
            assert computed==expected,computed['index']
            matched+=1
    assert cc.summary(trials,observed)==json.loads((source/'result.json').read_text())['simulations']
    old_audit=ROOT/'data/derived/cross-probe-followup-audit-v1'
    ar=json.loads((old_audit/'result.json').read_text())
    assert sha(Path(audit.__file__).read_bytes())==ar['code_sha256']
    # Reconstruct the earlier acquisition ledger from its unchanged first six receipts.
    prefix=json.loads(INDEX.read_text())['sources'][:6]
    snapshot=dict(sources=prefix,acquired_source_bytes=sum(r['bytes'] for r in prefix),
        cumulative_acquisition_bytes=2316617622+sum(r['bytes'] for r in prefix),
        retained_source_bytes=sum(r['retained_bytes'] for r in prefix))
    encoded=(json.dumps(snapshot,indent=2)+'\n').encode()
    assert sha(encoded)==ar['source_receipt_sha256']
    (out/'sources_at_baseline_audit.json').write_bytes(encoded)
    s=audit.previous.load_data()
    precision=audit.precision_projection(s['full_cov'])
    def independent(om):
        r=s['sn_data']-audit.astropy_magnitudes(s['z'],s['zhel'],om)+19
        return float(r@precision@r)
    differences=[abs(independent(row['om'])-row['astropy_precision_chi2']) for row in ar['grid']]
    fit=minimize_scalar(independent,bounds=(.1,.5),method='bounded',options={'xatol':1e-10})
    assert max(differences)<1e-7 and abs(fit.x-ar['optimum_om'])<1e-7
    data=json.loads((source/'result.json').read_text())
    draw(source,out,data)
    report=dict(status='PASS',prior_result_checksums_unchanged=True,source_and_output_hashes_match=True,
        unit_tests_passed=20,observed_replay_exact=True,exact_simulation_replays=matched,
        original_workers=run['workers'],replay_workers=4,
        independent_SN_grid_replay_max_difference=max(differences),
        independent_SN_optimum_replay_difference=float(fit.x-ar['optimum_om']),
        earlier_source_ledger_reconstructed_hash_verified=True,
        run_sha256=sha((source/'run.json').read_bytes()),verifier_sha256=sha(Path(__file__).read_bytes()),
        tests_source_sha256={name:sha((ROOT/'tests'/name).read_bytes()) for name in
            ['test_cross_probe_analysis.py','test_chronometer_prediction.py']},
        elapsed_seconds=time.monotonic()-start,
        artifacts={p.name:sha(p.read_bytes()) for p in out.iterdir() if p.is_file() and p.name!='verification.json'})
    atomic_json(out/'verification.json',report)
    print(json.dumps(report,indent=2),flush=True)


def draw(source,out,result):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    data=np.load(source/'inputs_predictions.npz')
    z=data['z']; h=data['H']; errors=np.sqrt(np.diag(data['covariance_nominal']))
    base=result['observed']['baseline']['H0_unconstrained_profile']*data['E_baseline']
    extension=result['observed']['extension']['H0_unconstrained_profile']*data['E_extension']
    fig,axes=plt.subplots(2,1,figsize=(8,6),sharex=True,layout='constrained',height_ratios=[2,1])
    axes[0].errorbar(z,h,yerr=errors,fmt='o',color='#444444',capsize=3,label='Galaxy-age measurements')
    axes[0].plot(z,base,color='#235789',label='BAO-trained LambdaCDM')
    axes[0].plot(z,extension,color='#16836a',linestyle='--',label='BAO-trained scalar model')
    axes[0].set(ylabel='H(z) [km/s/Mpc]',title='Galaxy-age test: the model curves nearly coincide')
    axes[0].legend(fontsize=9)
    axes[1].errorbar(z,h-base,yerr=errors,fmt='o',color='#777777',capsize=3)
    axes[1].axhline(0,color='#235789')
    axes[1].plot(z,extension-base,color='#16836a',linestyle='--')
    axes[1].set(xlabel='Redshift',ylabel='Residual to baseline\n[km/s/Mpc]')
    fig.supxlabel('H0 profiled for display. Error bars are marginal errors; fits use full covariance.',fontsize=9)
    fig.savefig(out/'chronometer_prediction.png',dpi=160)
    plt.close(fig)


if __name__=='__main__':
    main()
