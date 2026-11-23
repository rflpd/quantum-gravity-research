"""Bounded primary-source acquisition for the physical-comparator audit."""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


def main():
    out = Path('data/raw/direct-wave-comparator-audit-v1')
    out.mkdir(exist_ok=False)
    receipts = []
    def fetch(name, url):
        row = dict(name=name,url=url,utc=datetime.now(timezone.utc).isoformat())
        try:
            with urlopen(Request(url,headers={'User-Agent':'local-reproducible-research'}),timeout=30) as response:
                body = response.read(5_000_001)
                assert len(body)<=5_000_000, 'Acquisition size limit'
                row.update(status=response.status,final_url=response.url,
                           content_type=response.headers.get('Content-Type'))
            (out/name).write_bytes(body)
            row.update(bytes=len(body),sha256=hashlib.sha256(body).hexdigest())
        except Exception as exc:
            row.update(error=f'{type(exc).__name__}: {exc}')
            body = None
        receipts.append(row)
        (out/'receipts.json').write_text(json.dumps(dict(receipts=receipts,
            script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()),indent=2)+'\n')
        print(json.dumps(row),flush=True)
        return body
    urls = {
        'teukolsky.html':'https://bhptoolkit.org/modules/teukolsky/',
        'gremlin.html':'https://bhptoolkit.org/GremlinEq/',
        'teukode_paper.html':'https://arxiv.org/html/2603.19413v1',
        'schwarzschild_repo.json':'https://api.github.com/repos/JunquanSu/Schwarzschild_Greens_Function_Decomposition_Data',
        'kerrgeopy_commit.json':'https://api.github.com/repos/BlackHolePerturbationToolkit/KerrGeoPy/commits/HEAD',
    }
    bodies = {name:fetch(name,url) for name,url in urls.items()}
    if bodies['kerrgeopy_commit.json']:
        commit = json.loads(bodies['kerrgeopy_commit.json'])['sha']
        for file in ('README.md','kerrgeopy/plunge.py','kerrgeopy/frequencies.py','pyproject.toml'):
            fetch(file.replace('/','__'),
                  f'https://raw.githubusercontent.com/BlackHolePerturbationToolkit/KerrGeoPy/{commit}/{file}')


if __name__=='__main__':
    main()
