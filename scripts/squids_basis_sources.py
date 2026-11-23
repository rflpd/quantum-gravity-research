"""Capture only the source needed to independently check native SU3 ordering."""
import hashlib
import json
from pathlib import Path
import urllib.request
from datetime import datetime, timezone

COMMIT = '6dc69ab474782fc394e8683fb704c90dffeaad1a'


def main():
    out = Path('data/raw/squids-basis-v1')
    out.mkdir(exist_ok=False)
    paths = ['include/SQuIDS/SU_inc/MatrixToSU3.txt',
             'include/SQuIDS/SU_inc/SUToMatrix3.txt',
             'include/SQuIDS/SU_inc/Projector.txt', 'src/SUNalg.cpp']
    rows = []
    for path in paths:
        url = f'https://raw.githubusercontent.com/jsalvado/SQuIDS/{COMMIT}/{path}'
        row = dict(path=path, url=url, utc=datetime.now(timezone.utc).isoformat())
        with urllib.request.urlopen(url, timeout=30) as response:
            body = response.read(500_001)
            if len(body)>500_000:
                raise ValueError('Cap exceeded')
            (out/Path(path).name).write_bytes(body)
            row.update(status=response.status, bytes=len(body), sha256=hashlib.sha256(body).hexdigest())
        rows.append(row)
    (out/'receipts.json').write_text(json.dumps(dict(commit=COMMIT, sources=rows,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()), indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
