"""Install a checksum-pinned local Julia runtime; no global environment edits."""
import hashlib
import json
from pathlib import Path
import subprocess
import tarfile


def main():
    out = Path('data/raw/orca-julia-runtime-v1')
    out.mkdir(exist_ok=False)
    url = 'https://julialang-s3.julialang.org/bin/linux/x64/1.10/julia-1.10.10-linux-x86_64.tar.gz'
    archive = out / 'julia.tar.gz'
    command = ['curl', '--fail', '--location', '--max-time', '180', '--max-filesize', '200000000',
               '--output', str(archive), url]
    result = subprocess.run(command, capture_output=True, text=True)
    (out / 'download.log').write_text(result.stdout + result.stderr)
    report = dict(url=url, command=command, returncode=result.returncode,
        expected_sha256='6a78a03a71c7ab792e8673dc5cedb918e037f081ceb58b50971dfb7c64c5bf81')
    if archive.exists():
        report.update(bytes=archive.stat().st_size, sha256=hashlib.sha256(archive.read_bytes()).hexdigest())
    (out / 'receipt.json').write_text(json.dumps(report, indent=2) + '\n')
    assert result.returncode == 0 and report['sha256'] == report['expected_sha256']
    target = Path('.local-tools/orca-julia-v1')
    target.mkdir(parents=True, exist_ok=False)
    with tarfile.open(archive) as tar:
        assert sum(m.size for m in tar.getmembers()) < 1_000_000_000
        tar.extractall(target, filter='data')
    subprocess.run([str(target / 'julia-1.10.10/bin/julia'), '--startup-file=no', '--version'], check=True)


if __name__ == '__main__':
    main()
