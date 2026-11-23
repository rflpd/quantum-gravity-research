"""Known-mode Fourier control; not an NR extraction or physics result."""
import ast
import hashlib
import json
from pathlib import Path

import numpy as np


def main():
    path = Path('data/raw/direct-wave-filter-v1/gw_data.py')
    payload = path.read_bytes()
    tree = json.loads(Path('data/raw/direct-wave-tree-v1/tree.json').read_text())
    blob = hashlib.sha1(b'blob '+str(len(payload)).encode()+b'\0'+payload).hexdigest()
    assert blob == next(x['sha'] for x in tree['tree'] if x['path']=='qnm_filter/gw_data.py')
    parsed = ast.parse(payload)
    cls = next(x for x in parsed.body if isinstance(x, ast.ClassDef) and x.name=='FilterBase')
    method = next(x for x in cls.body if isinstance(x, ast.FunctionDef) and x.name=='pos_filter')
    # Execute only the reviewed one-line algebraic method, not upstream imports.
    ns = {'np': np}
    exec(compile(ast.Module(body=[method], type_ignores=[]), str(path), 'exec'), ns)
    omega = .5-.1j
    results = []
    for half_span in (102.4, 204.8):
        for dt in (.1, .05, .025):
            t = np.arange(-half_span, half_span, dt)
            t = (np.arange(len(t))-len(t)//2)*dt
            x = np.zeros(len(t), dtype=complex)
            positive = t >= 0
            x[positive] = np.exp(-1j*omega*t[positive])
            x[t==0] *= .5
            w = 2*np.pi*np.fft.fftfreq(len(t), dt)
            filt = ns['pos_filter'](None, w, omega)
            independent = (w-omega.real+1j*.1)/(w-omega.real-1j*.1)
            assert np.max(np.abs(filt-independent)) < 1e-14
            y = np.fft.fft(filt*np.fft.ifft(x, norm='ortho'), norm='ortho')
            wrong = np.fft.fft(np.conj(filt)*np.fft.ifft(x, norm='ortho'), norm='ortho')
            reference = np.zeros(len(t), dtype=complex)
            negative = t < 0
            reference[negative] = -np.exp(-1j*np.conj(omega)*t[negative])
            post = (t>=10) & (t<=50)
            interior = (np.abs(t)>=10) & (np.abs(t)<=50)
            suppression = float(np.linalg.norm(y[post])/np.linalg.norm(x[post]))
            norm_error = float(abs(np.linalg.norm(y)/np.linalg.norm(x)-1))
            reference_error = float(np.linalg.norm((y-reference)[interior])/np.linalg.norm(reference[interior]))
            wrong_ratio = float(np.linalg.norm(wrong[post])/np.linalg.norm(x[post]))
            assert suppression < .02 and norm_error < 1e-12 and wrong_ratio > .5
            results.append(dict(half_span=half_span,dt=dt,post_onset_ratio=suppression,
                                total_norm_error=norm_error,analytic_reference_error=reference_error,
                                wrong_sign_post_ratio=wrong_ratio))
    out=Path('data/derived/direct-wave-filter-control-v1')
    out.mkdir(exist_ok=False)
    report=dict(source_sha256=hashlib.sha256(payload).hexdigest(), git_blob=blob,
                controls=results, scope='Synthetic known-mode convention control only')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()
