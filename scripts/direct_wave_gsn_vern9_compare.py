"""Direct independent IN comparison, with fixed tolerance and no scale fitting."""
import argparse
import hashlib
import json
from pathlib import Path
import tomllib

import numpy as np
from direct_wave_piecewise_integral import PiecewiseIn,angular_for


def main(parent):
    receipts_path=Path('data/raw/direct-wave-gsn-runtime-v1/receipts.json')
    receipts=json.loads(receipts_path.read_text())
    assert receipts['commit']=='c21fd88704aec780543a7af3b98c9d6b5b0b4f2e'
    for entry in receipts['rows']:
        blob=Path(entry['path']).read_bytes()
        assert len(blob)==entry['bytes']
        assert hashlib.sha256(blob).hexdigest()==entry['sha256']
        assert hashlib.sha1(f'blob {len(blob)}\0'.encode()+blob).hexdigest()==entry['git_blob']
    process=json.loads((parent/'report.json').read_text())
    assert process['status']=='complete'
    for path,value in process['hashes'].items():
        assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==value
    data=tomllib.loads((parent/'radial.toml').read_text())
    assert data['batch_terminal'] and len(data['rows'])==2
    rows=sorted(data['rows'],key=lambda r:r['level'])
    assert [r['level'] for r in rows]==[1,2]
    assert Path(data['module_path']).resolve()==Path('data/raw/direct-wave-gsn-runtime-v1/package/src/GeneralizedSasakiNakamura.jl').resolve()
    assert all(r['omega']==.5 and r['bc']=='IN' and r['status']=='complete' for r in rows)
    assert all(r['normalization']=='UNIT_TEUKOLSKY_TRANS' for r in rows)
    assert [(r['inner'],r['outer'],r['tolerance']) for r in rows]==[(-30.,200.,1e-10),(-40.,400.,1e-12)]
    radii=np.array(rows[0]['radii'])
    assert np.array_equal(radii,rows[1]['radii'])
    lam=angular_for(.5)['lam']
    local=PiecewiseIn(.5,lam).evaluate(radii)
    coarse,fine=[np.array([[complex(*z) for z in r[key]] for key in ('values','derivatives')]) for r in rows]
    difference=abs(fine-local)/np.maximum(abs(local),1e-300)
    refinement=abs(fine-coarse)/np.maximum(abs(fine),1e-300)
    eig=max(abs(complex(*r['lambda'])-lam) for r in rows)
    trans=max(abs(complex(*r['transmission'])-1) for r in rows)
    a=.7; root=np.sqrt(1-a*a); rp,rm=1+root,1-root
    star=radii+rp/root*np.log((radii-rp)/2)-rm/root*np.log((radii-rm)/2)
    star_error=max(float(np.max(abs(np.array(r['rstar'])-star))) for r in rows)
    threshold=1e-6
    passed=bool(np.isfinite(difference).all() and np.isfinite(refinement).all() and
                np.max(difference)<threshold and np.max(refinement)<threshold and
                eig<1e-10 and trans<1e-12 and star_error<1e-12)
    paths=[Path(__file__),parent/'report.json',parent/'radial.toml',receipts_path,
           Path('scripts/direct_wave_piecewise_integral.py'),
           Path('data/derived/direct-wave-angular-gate-v1/report.json')]
    report=dict(radii=radii.tolist(),relative_value_error=difference[0].tolist(),
        relative_derivative_error=difference[1].tolist(),max_relative_error=float(np.max(difference)),
        max_relative_refinement=float(np.max(refinement)),eigenvalue_error=float(eig),
        transmission_error=float(trans),rstar_error=star_error,relative_threshold=threshold,gate_pass=passed,
        verified_source_files=len(receipts['rows']),source_commit=receipts['commit'],
        hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        scope='One positive frequency, IN only, six exterior radii; no UP, Wronskian, negative-frequency or full-waveform validation.')
    out=Path('data/derived/direct-wave-gsn-vern9-comparison-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--parent',type=Path,default=Path('data/derived/direct-wave-gsn-extended-v1'))
    main(parser.parse_args().parent)
