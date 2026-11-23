"""Three bounded pinned-history responses; no posterior inference."""
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'data/raw/nonlinear-history-v1'


def main():
    OUT.mkdir(exist_ok=True)
    requests = [
        ('posterior', 'nonlinear-ringdown-GW250114', '74aca485e28cd5a46de595bb55e211f2ebfc3d02', 'posterior/H1L1-INFERENCE_TGR4.hdf'),
        ('config', 'nonlinear-ringdown-GW250114', '74aca485e28cd5a46de595bb55e211f2ebfc3d02', 'config/inference-test-amplitude4.ini'),
        ('plugin', 'TestingGR_with_Gravwaves', '93f98891ab2eb3431dcff3727116eca8eb5dc1a2', 'tgr/nrsurqnm.py')]
    rows = []
    for label, repo, commit, path in requests:
        url = f'https://api.github.com/repos/yi-fan-wang/{repo}/commits?'+urlencode(dict(sha=commit, path=path, per_page=100))
        dest = OUT / (label+'.json')
        if dest.exists():
            data = dest.read_bytes()
        else:
            with urlopen(url, timeout=30) as response:
                data = response.read(1024**2+1)
                links = response.headers.get('Link', '')
            assert len(data) <= 1024**2 and 'rel="next"' not in links
            dest.write_bytes(data)
        commits = json.loads(data)
        assert isinstance(commits, list) and len(commits) < 100
        rows.append(dict(label=label, url=url, bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                         commits=[dict(sha=c['sha'], date=c['commit']['committer']['date'],
                                       message=c['commit']['message']) for c in commits]))
    report = dict(responses=rows, retained_bytes=sum(r['bytes'] for r in rows))
    report['cumulative_retained_source_bytes'] = 4290834381+report['retained_bytes']
    receipt = OUT / 'receipt.json'
    if receipt.exists():
        previous = json.loads(receipt.read_text())
        assert all(previous[k] == v for k, v in report.items())
        print('Exact history replay PASS')
    else:
        report['retrieved_utc'] = datetime.now(timezone.utc).isoformat()
        receipt.write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
