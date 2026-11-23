"""Preserve author methods and freeze labelled exploratory validation folds."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import urllib.request


def galaxy_folds(names):
    if len(names) != len(set(names)):
        raise ValueError('Duplicate galaxy IDs')
    ordered = sorted(names, key=lambda name: hashlib.sha256(
        ('sparc-local-v1:'+name).encode('ascii')).hexdigest())
    return {name: index % 5 for index, name in enumerate(ordered)}


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-local-methods-v1'
    raw.mkdir(exist_ok=False)
    receipts = []
    for name, url in [('author-index.html', 'https://astroweb.case.edu/SPARC/'),
                      ('li2018.html', 'https://arxiv.org/html/1803.00022v2')]:
        with urllib.request.urlopen(url, timeout=30) as response:
            data = response.read(4*1024**2+1)
            receipt = dict(name=name, url=url, final_url=response.url,
                           status=response.status, utc=datetime.now(timezone.utc).isoformat())
        if len(data) > 4*1024**2 or b'<html' not in data[:4096].lower():
            raise ValueError('Unexpected source response')
        (raw/name).write_bytes(data)
        receipt.update(bytes=len(data), sha256=hashlib.sha256(data).hexdigest())
        receipts.append(receipt)
        (raw/'receipts.json').write_text(json.dumps(receipts, indent=2)+'\n')
    path = root/'data/derived/sparc-selection-v1/selection.json'
    selection = json.loads(path.read_text())
    members = [r for r in selection['membership'] if r['keep_galaxy']]
    folds = galaxy_folds([r['galaxy'] for r in members])
    rows = [dict(**r, fold=folds[r['galaxy']]) for r in members]
    result = dict(sample='sparc-local-v1', historical_reproduction=False,
                  independent_confirmation=False,
                  status='Exploratory cross-validation; all observations previously audited',
                  selection_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
                  fold_rule='Sort SHA256(sparc-local-v1:Galaxy), assign rank modulo 5',
                  fold_galaxies=[sum(r['fold'] == i for r in rows) for i in range(5)],
                  fold_points=[sum(r['retained_rows'] for r in rows if r['fold'] == i) for i in range(5)],
                  membership=rows, methods=receipts)
    out = root/'data/derived/sparc-local-sample-v1'
    out.mkdir(exist_ok=False)
    (out/'sample.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('membership','methods')}, indent=2))


if __name__ == '__main__':
    main()
