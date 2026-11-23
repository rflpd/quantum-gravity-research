"""Pin official S2-only response/data and inspect, without executing its notebook."""
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path('data/raw/xenon-s2-release-v1')
    out.mkdir(exist_ok=False)
    receipts = []

    def fetch(name, url, cap=4000000):
        with urllib.request.urlopen(url, timeout=35) as response:
            data = response.read(cap+1)
        assert len(data) <= cap
        (out/name).write_bytes(data)
        receipts.append(dict(name=name, url=url, bytes=len(data),
                             sha256=hashlib.sha256(data).hexdigest()))
        (out/'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
        return data

    tree = json.loads(fetch('tree.json',
        'https://api.github.com/repos/XENON1T/s2only_data_release/git/trees/master?recursive=1'))
    assert not tree.get('truncated')
    wanted = {'README.md', 'example_analysis.ipynb', 's2_response_er.csv',
              's2_binning_info.csv', 'events_after_cuts.csv',
              'events_after_cuts_training.csv', 'er_and_cevns_background.csv'}
    entries = {entry['path']: entry for entry in tree['tree'] if entry['path'] in wanted}
    assert set(entries) == wanted
    assert sum(item['size'] for item in entries.values()) < 12000000
    for name, item in sorted(entries.items()):
        assert item['type'] == 'blob' and item['size'] < 4000000
        data = fetch(name, f"https://raw.githubusercontent.com/XENON1T/s2only_data_release/{tree['sha']}/{name}")
        assert len(data) == item['size']
        git_hash = hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
        assert git_hash == item['sha']
    (out/'verified.json').write_text(json.dumps(dict(tree_sha=tree['sha'],
        verified_git_blobs=len(entries),
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
    print((out/'verified.json').read_text())
    notebook = json.loads((out/'example_analysis.ipynb').read_text())
    for cell in notebook['cells']:
        source = ''.join(cell['source'])
        if any(term in source.lower() for term in ('uncert', 'percent', 'quantile', 'poisson', 'response', 'conserv')):
            print(source[:6000])


if __name__ == '__main__':
    main()
