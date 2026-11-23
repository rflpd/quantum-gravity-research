"""Decode verified local SXS files with strict validation and frame controls."""
import hashlib
import importlib.metadata
import inspect
import json
from pathlib import Path
import shutil
import socket

import numpy as np


def no_network(*args, **kwargs):
    raise RuntimeError('Network disabled for local waveform decoding')


def main(raw='data/raw/direct-wave-sxs-pair-v1',
         output='data/derived/direct-wave-decoded-v1',
         install_report='data/derived/direct-wave-decoded-v1/install.json'):
    socket.socket.connect = no_network
    socket.create_connection = no_network
    from sxs.waveforms.format_handlers import rotating_paired_diff_multishuffle_bzip2 as codec
    from sxs import Metadata
    raw = Path(raw)
    receipts = json.loads((raw/'receipts.json').read_text())
    for receipt in receipts:
        assert 'error' not in receipt
        payload = (raw/receipt['name']).read_bytes()
        assert hashlib.sha256(payload).hexdigest() == receipt['sha256']
    results, arrays = [], {}
    for sim in ('0305', '0178'):
        path = raw/f'{sim}_Strain_N2.h5'
        sidecar = json.loads(path.with_suffix('.json').read_text())
        metadata = Metadata.from_file(raw/f'{sim}_metadata.json')
        inertial = codec.load(path, metadata=metadata, ignore_validation=False, check_md5=True, transform_to_inertial=True)
        rotating = codec.load(path, metadata=metadata, ignore_validation=False, check_md5=True, transform_to_inertial=False)
        other = rotating.to_inertial_frame()
        data = np.asarray(inertial)
        time = np.asarray(inertial.t)
        assert len(time)==sidecar['validation']['n_times']
        assert np.all(np.isfinite(data)) and np.all(np.diff(time)>0)
        error = float(np.linalg.norm(data-np.asarray(other))/np.linalg.norm(data))
        assert error < 1e-12
        full_norm = np.linalg.norm(data,axis=1)
        rot_norm = np.linalg.norm(np.asarray(rotating),axis=1)
        norm_error = float(np.max(np.abs(full_norm-rot_norm))/np.max(full_norm))
        assert norm_error < 1e-12
        h22 = data[:,inertial.index(2,2)]
        peak = float(time[np.argmax(full_norm)])
        arrays[sim] = dict(time=time, h22=h22, full_norm=full_norm)
        results.append(dict(sim=sim,n_times=len(time),shape=list(data.shape),
                            time_range=[float(time[0]),float(time[-1])],
                            dt_range=[float(np.diff(time).min()),float(np.diff(time).max())],
                            full_norm_peak_time=peak,
                            h22_peak_time=float(time[np.argmax(np.abs(h22))]),
                            frame_path_relative_error=error,rotation_norm_error=norm_error,
                            frame_type=str(inertial.frame_type),
                            input_sha256=hashlib.sha256(path.read_bytes()).hexdigest()))
    out=Path(output)
    out.mkdir(exist_ok=False)
    for sim, array in arrays.items():
        target=out/f'{sim}.npz'
        np.savez(target, **array)
        next(r for r in results if r['sim']==sim)['output_sha256']=hashlib.sha256(target.read_bytes()).hexdigest()
    packages={d.metadata['Name']:d.version for d in importlib.metadata.distributions()}
    source=Path(inspect.getfile(codec))
    report=dict(results=results, packages=packages,
                codec_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                scope='Same-library frame-path consistency, not independent decoder validation')
    shutil.copyfile(install_report,out/'install.json')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(results,indent=2),flush=True)


if __name__=='__main__':
    main()
