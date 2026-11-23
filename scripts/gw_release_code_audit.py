"""Bounded release-script acquisition and non-executing notebook source scan."""
import hashlib
import json
from pathlib import Path
import re
import shutil
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def main():
    manifest = ROOT/'data/raw/target-selection-v1/cosmology_release.json'
    files = [f for f in json.loads(manifest.read_text())['files']
             if f['key'].endswith(('.py','.ipynb'))]
    assert sum(f['size'] for f in files) < 2*1024**2
    assert shutil.disk_usage(ROOT).free > 100*1024**3
    out = ROOT/'data/raw/gw-release-code-v1'
    receipt_path = out/'receipt.json'
    replay = receipt_path.exists()
    if out.exists() and not replay:
        raise RuntimeError('Incomplete directory requires inspection')
    if replay:
        old = json.loads(receipt_path.read_text())
        assert old['complete']
    else:
        out.mkdir(parents=True)
    records, hits = [], []
    terms = re.compile(r'peak_constraint|run_sampler|hierarchical_likelihood|likelihood_variance_thr|neffINJ|neffPE|conversion_function', re.I)
    try:
        for f in files:
            path = out/f['key']
            if replay:
                payload = path.read_bytes()
            else:
                assert f['size'] < 512*1024
                with urlopen(f['links']['self'], timeout=45) as response:
                    payload = response.read(512*1024+1)
                assert len(payload) == f['size']
                assert 'md5:'+hashlib.md5(payload).hexdigest() == f['checksum']
                path.write_bytes(payload)
            assert len(payload) == f['size']
            assert 'md5:'+hashlib.md5(payload).hexdigest() == f['checksum']
            records.append(dict(key=f['key'], url=f['links']['self'], bytes=len(payload),
                                sha256=hashlib.sha256(payload).hexdigest(), md5=f['checksum']))
            if path.suffix == '.ipynb':
                notebook = json.loads(payload)
                sources = [(i, ''.join(c['source'])) for i,c in enumerate(notebook['cells']) if c['cell_type']=='code']
            else:
                sources = [(None, payload.decode())]
            for cell, source in sources:
                for lineno, line in enumerate(source.splitlines(), 1):
                    if terms.search(line):
                        hits.append(dict(file=f['key'], cell=cell, line=lineno, text=line))
        result = dict(complete=True, files=records, production_term_hits=hits,
                      bytes=sum(r['bytes'] for r in records),
                      cumulative_retained_source_bytes=3628230837+sum(r['bytes'] for r in records),
                      manifest_sha256=hashlib.sha256(manifest.read_bytes()).hexdigest(),
                      fetched_code_executed=False)
        if replay:
            assert old == result
            print('Exact release-code audit replay passed.')
        else:
            receipt_path.write_text(json.dumps(result, indent=2)+'\n')
        print(json.dumps({k:v for k,v in result.items() if k!='files'}, indent=2))
        print('FILES', [r['key'] for r in records])
    except Exception:
        if not replay:
            receipt_path.write_text(json.dumps(dict(complete=False, files=records), indent=2)+'\n')
        raise


if __name__ == '__main__':
    main()
