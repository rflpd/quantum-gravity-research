"""Pin collaboration-hosted flux and parser blobs; not a dependency install."""
import base64
import hashlib
import json
from pathlib import Path
import urllib.request


def main():
    out = Path('data/raw/orca-flux-mirror-v1')
    out.mkdir(exist_ok=False)
    rows = []
    for name, sha in [('frj-nu-20-01-000.d', '205ebb30d4ce03e7da936a170933258b8411581f'),
                      ('NuFlux.jl', 'c5e323931a57766edb7b289694529f9ce27401ba')]:
        url = 'https://api.github.com/repos/KM3NeT/NuFlux.jl/git/blobs/' + sha
        with urllib.request.urlopen(url, timeout=30) as response:
            metadata = response.read(300001)
            assert len(metadata) <= 300000
        d = json.loads(metadata)
        assert d['encoding'] == 'base64'
        payload = base64.b64decode(d['content'])
        assert hashlib.sha1(b'blob ' + str(len(payload)).encode() + b'\0' + payload).hexdigest() == sha
        (out / name).write_bytes(payload)
        (out / (name + '.metadata.json')).write_bytes(metadata)
        rows.append(dict(name=name, url=url, git_blob=sha, bytes=len(payload),
                         sha256=hashlib.sha256(payload).hexdigest()))
    (out / 'receipts.json').write_text(json.dumps(dict(sources=rows,
        runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        caveat='GitHub v0.1.6 tree differs from notebook manifest tree; no exact dependency equivalence claimed'), indent=2) + '\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
