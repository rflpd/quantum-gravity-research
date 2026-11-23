"""Record installed fork identity and full environment without imports."""
import hashlib
import importlib.metadata as md
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    rows = []
    for package, label, paths in [
        ('PyCBC', 'pycbc', ['pycbc/inference/sampler/base_cube.py', 'pycbc/inference/sampler/dynesty.py',
                           'pycbc/inference/models/hierarchical.py', 'pycbc/inference/models/gated_gaussian_noise.py',
                           'pycbc/waveform/generator.py', 'pycbc/conversions.py']),
        ('tgr', 'plugin', ['tgr/nrsurqnm.py'])]:
        dist = md.distribution(package)
        tree = json.loads((ROOT / f'data/raw/nonlinear-ringdown-source-v1/{label}/tree.json').read_text())
        expected = {r['path']: r for r in tree['tree']}
        for path in paths:
            data = Path(dist.locate_file(path)).read_bytes()
            blob = hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()
            assert blob == expected[path]['sha']
            rows.append(dict(package=package, path=path, git_blob_sha1=blob,
                             sha256=hashlib.sha256(data).hexdigest()))
    versions = sorted((d.metadata['Name'], d.version) for d in md.distributions())
    report = dict(verified_installed_sources=rows, installed_versions=versions,
                  scope='Selected scientific call-path files match pinned trees; built extensions not independently rederived')
    target = ROOT / 'data/derived/nonlinear-ringdown-inventory-v1/installed_runtime.json'
    target.write_text(json.dumps(report, indent=2)+'\n')
    print('Installed pinned source checks:', len(rows), 'packages:', len(versions))


if __name__ == '__main__':
    main()
