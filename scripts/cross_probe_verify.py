"""Offline artifact verification and all-seed replay with four process workers."""
import json
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import subprocess
import time

import numpy as np

import cross_probe_analysis as a
from cross_probe_fetch import ROOT, sha


def main():
    folder=ROOT/'data/derived/cross-probe-v1-final'
    out=ROOT/'data/derived/cross-probe-v1-verification'
    out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic()
    run=json.loads((folder/'run.json').read_text())
    for name,digest in run['artifacts'].items():
        assert sha((folder/name).read_bytes())==digest, name
    assert sha(Path(a.__file__).read_bytes())==run['code_sha256']
    tests=subprocess.run([str(ROOT/'.venv/bin/python'),'-m','unittest','discover',
        '-s','tests','-p','test_cross_probe_analysis.py','-v'],cwd=ROOT,capture_output=True,text=True)
    (out/'tests.txt').write_text(tests.stdout+tests.stderr)
    assert tests.returncode==0
    a.STATE=a.load_data()
    observed=a.compare(a.STATE,a.STATE['bao_data'],a.STATE['sn_data'])
    expected=json.loads((folder/'observed.json').read_text())
    assert observed==expected, 'Observed fit replay differs'
    tasks=json.loads((folder/'tasks.json').read_text())
    trials=[json.loads(line) for line in (folder/'trials.jsonl').read_text().splitlines()]
    assert len(tasks)==len(trials)==1024
    matched=0
    with ProcessPoolExecutor(max_workers=4,mp_context=mp.get_context('fork')) as pool:
        for actual,expected_trial in zip(pool.map(a.simulate,tasks,chunksize=4),trials,strict=True):
            assert actual==expected_trial, f'Replay mismatch: {actual["index"]}'
            matched+=1
            if matched%256==0:
                print('Offline replay',matched,'/1024',flush=True)
    summary=a.summarize_toys(trials,observed)
    result=json.loads((folder/'result.json').read_text())
    assert summary==result['simulation_summary']
    selected=json.loads((folder/'data_checks.json').read_text())
    final=dict(status='PASS',all_artifact_hashes_match=True,input_hashes_match=True,
        observed_replay_exact=True,trial_replay_exact=matched,replay_workers=4,
        original_workers=run['workers'],tests_passed=True,tests_log_sha256=sha((out/'tests.txt').read_bytes()),
        n_unique_sn=selected['n_unique_sn'],n_sn_rows=selected['n_sn_rows'],
        elapsed_seconds=time.monotonic()-start,verified_run_sha256=sha((folder/'run.json').read_bytes()),
        verifier_sha256=sha(Path(__file__).read_bytes()))
    a.atomic_json(out/'verification.json',final)
    print(json.dumps(final),flush=True)
    draw_plot(trials,observed,out)


def draw_plot(trials,observed,out):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig,axes=plt.subplots(1,2,figsize=(11,4.3),layout='constrained')
    colors=['#235789','#16836a','#b85042']
    for name,color,label in zip(['null_028','null_030','null_032'],colors,['0.28','0.30','0.32']):
        values=np.sort([r['T'] for r in trials if r['group']==name])
        x=np.unique(values)
        tail=np.array([(1+np.sum(values>=v))/257 for v in x])
        axes[0].step(x,tail,where='pre',color=color,label='Null Omega_m='+label)
        axes[0].plot(observed['T'],(1+np.sum(values>=observed['T']))/257,'o',color=color,markersize=4)
    axes[0].axvline(observed['T'],color='#151515',linestyle='--',label='Observed T=4.12')
    axes[0].axhline(.01,color='#777777',linestyle=':',label='Preset threshold')
    axes[0].set(xlim=(-2,9),ylim=(.003,1.05),yscale='log',xlabel='Held-out chi-square improvement T',
                ylabel='Simulated upper-tail probability',title='Small gain; follow-up gate not passed')
    axes[0].legend(fontsize=8,loc='upper right')
    values=[r['T'] for r in trials if r['group']=='injection']
    axes[1].hist(values,bins=25,color='#235789',edgecolor='white')
    axes[1].axvline(observed['T'],color='#151515',linestyle='--')
    axes[1].set(xlabel='Held-out chi-square improvement T',ylabel='Simulation count',
                title='Sensitivity control: injected w=-0.8')
    fig.suptitle('DESI DR2 BAO -> Pantheon+ prediction: not a discovery',fontsize=13)
    fig.savefig(out/'predictive_test.png',dpi=160)
    plt.close(fig)


if __name__=='__main__':
    main()
