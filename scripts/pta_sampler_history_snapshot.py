"""Preserve inspected upstream history and EPTA dependency evidence."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import subprocess


def main():
    root = Path(__file__).resolve().parents[1]
    out = root / 'data/raw/pta-sampler-history-v1'
    out.mkdir(exist_ok=False)
    sampler = '/tmp/pta-sampler-history-audit'
    epta = '/tmp/epta-extensions-audit'
    introduction = '862ca79c349b670cf5bc160e17f255d0612f4e86'
    fix = '58e85522787cab8930572b4483ea85db8eb1d650'
    pinned = '1e80ab986a3a7492c13457e6182c8cf5823a16fa'
    jobs = [
        ('introduction.diff', sampler, ['show', introduction, '--', 'PTMCMCSampler/PTMCMCSampler.py']),
        ('fix.diff', sampler, ['show', fix, '--', 'PTMCMCSampler/PTMCMCSampler.py']),
        ('requirements.txt', epta, ['show', pinned + ':requirements.txt']),
        ('setup.py', epta, ['show', pinned + ':setup.py']),
        ('sampler.py', epta, ['show', pinned + ':enterprise_extensions/sampler.py']),
        ('model_utils.py', epta, ['show', pinned + ':enterprise_extensions/model_utils.py']),
    ]
    rows = []
    for name, repo, args in jobs:
        data = subprocess.check_output(['git', '-C', repo, *args], timeout=30)
        (out / name).write_bytes(data)
        remote = subprocess.check_output(['git', '-C', repo, 'remote', 'get-url', 'origin'], text=True).strip()
        rows.append(dict(name=name, remote=remote, git_args=args,
                         utc=datetime.now(timezone.utc).isoformat(), bytes=len(data),
                         sha256=hashlib.sha256(data).hexdigest()))
    (out / 'receipts.json').write_text(json.dumps(rows, indent=2)+'\n')
    print(json.dumps(rows, indent=2))


if __name__ == '__main__':
    main()
