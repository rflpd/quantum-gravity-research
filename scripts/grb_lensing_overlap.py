"""Match published candidate identifiers, not claim gravitational lensing."""
import csv
import hashlib
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup


def main():
    source = Path('data/raw/grb-lensing-source-v1/cluster_search2026.html')
    soup = BeautifulSoup(source.read_text(), 'html.parser')
    table = soup.find(id='S3.T1')
    assert table is not None
    candidates = []
    for row in table.find_all('tr'):
        cells = [c.get_text(' ', strip=True) for c in row.find_all(['td', 'th'])]
        if cells and re.fullmatch(r'\d{6}[A-Z]?', cells[0]):
            candidates.append(dict(grb='GRB'+cells[0], source_cells=cells))
    assert len(candidates) == len({r['grb'] for r in candidates}) == 17
    with Path('data/raw/grb-liv-inputs-v1/Data/lag_data/GRBPARAM.csv').open() as handle:
        rows = [r for r in csv.reader(handle) if r]
    lag_names = set(rows[0][1:])
    assert len(lag_names) == 32
    overlap = sorted(lag_names & {r['grb'] for r in candidates})
    report = dict(source='https://arxiv.org/html/2604.06311v1',
                  source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
                  candidates=candidates, exact_id_overlap=overlap,
                  limitation='Candidate associations are not confirmed repeated images; exact identifiers only')
    out = Path('data/derived/grb-lensing-overlap-v1')
    out.mkdir(exist_ok=False)
    (out/'report.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps(dict(candidates=len(candidates), lag_bursts=len(lag_names), overlap=overlap)))


if __name__ == '__main__':
    main()
