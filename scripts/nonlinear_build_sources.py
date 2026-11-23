"""Bounded pinned source archives and blob-verified build trees."""
import hashlib
import json
from pathlib import Path
import tarfile
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/nonlinear-build-v1'
BUILD = ROOT / '.tools/nonlinear-build'


def main():
    RAW.mkdir(exist_ok=True)
    BUILD.mkdir(exist_ok=True)
    rows = []
    for label, repo, commit in [
        ('pycbc', 'yi-fan-wang/pycbc', 'b376d71884b8fc5fcd8e7f408fbc17a5a5d33eae'),
        ('plugin', 'yi-fan-wang/TestingGR_with_Gravwaves', '93f98891ab2eb3431dcff3727116eca8eb5dc1a2')]:
        url = f'https://codeload.github.com/{repo}/tar.gz/{commit}'
        archive = RAW / (label+'.tar.gz')
        if not archive.exists():
            with urlopen(url, timeout=60) as response:
                data = response.read(100*1024**2+1)
            assert len(data) <= 100*1024**2
            archive.write_bytes(data)
        data = archive.read_bytes()
        tree = json.loads((ROOT / f'data/raw/nonlinear-ringdown-source-v1/{label}/tree.json').read_text())
        expected = {r['path']: r for r in tree['tree'] if r['type'] == 'blob'}
        seen = set()
        total = 0
        with tarfile.open(archive) as tar:
            for member in tar:
                if member.isdir():
                    continue
                assert member.isfile() or member.issym(), f'Unsupported member {member.name}'
                relative = Path(*Path(member.name).parts[1:])
                assert '..' not in relative.parts and not relative.is_absolute()
                name = relative.as_posix()
                assert name in expected and name not in seen
                total += member.size
                assert total < 300*1024**2
                blob = member.linkname.encode() if member.issym() else tar.extractfile(member).read()
                assert hashlib.sha1(b'blob '+str(len(blob)).encode()+b'\0'+blob).hexdigest() == expected[name]['sha']
                dest = BUILD / label / relative
                dest.parent.mkdir(parents=True, exist_ok=True)
                if member.issym():
                    assert (dest.parent / member.linkname).resolve().is_relative_to((BUILD / label).resolve())
                    if dest.is_symlink():
                        assert str(dest.readlink()) == member.linkname
                    else:
                        assert not dest.exists()
                        dest.symlink_to(member.linkname)
                    seen.add(name)
                    continue
                if dest.exists():
                    assert dest.read_bytes() == blob
                else:
                    dest.write_bytes(blob)
                seen.add(name)
        assert seen == set(expected)
        rows.append(dict(label=label, commit=commit, url=url, bytes=len(data),
                         sha256=hashlib.sha256(data).hexdigest(), verified_blobs=len(seen), expanded_bytes=total))
    report = dict(files=rows, retained_bytes=sum(r['bytes'] for r in rows))
    report['cumulative_retained_source_bytes'] = 4185796058+report['retained_bytes']
    (RAW / 'receipt.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
