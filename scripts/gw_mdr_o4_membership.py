"""Freeze alpha-zero membership without evaluating new density values."""
import ast
import csv
import gzip
import hashlib
import io
import json
from pathlib import Path
import tarfile

ROOT = Path(__file__).resolve().parents[1]


def main():
    raw = ROOT / 'data/raw/gw-mdr-o4-v1'
    archive = raw / 'MDR.tar.gz'
    receipt = json.loads((raw / 'receipt.json').read_text())
    with archive.open('rb') as stream:
        digest = hashlib.file_digest(stream, 'sha256').hexdigest()
    assert digest == receipt['sha256']
    assert archive.stat().st_size == receipt['bytes']
    expanded = 0
    with gzip.open(archive, 'rb') as stream:
        for chunk in iter(lambda: stream.read(1024**2), b''):
            expanded += len(chunk)
            assert expanded < 2 * 1024**3
    previous = json.loads((ROOT / 'data/derived/gw-mdr-v1/density_audit.json').read_text())
    previous_hashes = {row['event']: row['sha256'] for row in previous['rows']}
    with tarfile.open(archive) as tar:
        members = tar.getmembers()
        names = [m.name for m in members]
        assert len(names) == len(set(names))

        def read(name):
            member = tar.getmember(name)
            assert member.isfile() and member.size < 10 * 1024**2
            return tar.extractfile(member).read()

        source = read('MDR/mdr_plots.py')
        assignments = {}
        for node in ast.parse(source).body:
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id in {'o3_events', 'o4a_events', 'excluded'}:
                        assert target.id not in assignments
                        assignments[target.id] = ast.literal_eval(node.value)
        mapping_bytes = read('MDR/o4a_gw_s_name_map.csv')
        rows = list(csv.DictReader(io.StringIO(mapping_bytes.decode())))
        mapping = {row['superevent_id']: row['gw_name'] for row in rows}
        assert len(mapping) == len(rows)
        old = assignments['o3_events']
        new = [mapping[event] for event in assignments['o4a_events']
               if event not in assignments['excluded']]
        excluded = [mapping[event] for event in assignments['excluded']]
        assert len(old) == len(set(old)) == 43
        assert set(old) == set(previous_hashes)
        assert len(new) == len(set(new)) == 40
        assert excluded == ['GW231123_135430']
        assert not set(old) & set(new)
        selected = [f'MDR/pdfs/GWTC-4/mdr_{event}_alpha_0p0_pdf.dat' for event in new]
        assert all(name in names for name in selected)
        default_new = {name for name in names if name.startswith('MDR/pdfs/GWTC-4/')
                       and name.endswith('_alpha_0p0_pdf.dat')}
        assert default_new == set(selected) | {
            f'MDR/pdfs/GWTC-4/mdr_{excluded[0]}_alpha_0p0_pdf.dat'}
        comparisons = []
        for event in old:
            name = f'MDR/pdfs/GWTC-3/mdr_{event}_alpha_0p0_pdf.dat'
            sha = hashlib.sha256(read(name)).hexdigest()
            comparisons.append(dict(event=event, member=name, sha256=sha,
                                    previous_sha256=previous_hashes[event],
                                    identical=sha == previous_hashes[event]))
    report = dict(
        source_sha256=digest, compressed_bytes=archive.stat().st_size,
        gzip_eof_crc_check='PASS', expanded_stream_bytes=expanded,
        script_sha256=hashlib.sha256(source).hexdigest(),
        event_mapping_sha256=hashlib.sha256(mapping_bytes).hexdigest(),
        selection='Author alpha-zero default combined selection, frozen before new density inspection',
        old_events=old, new_events=new, excluded_new_events=excluded,
        new_members=selected, old_member_comparisons=comparisons,
        new_density_values_read=False, publisher_checksum_verified=False,
        limitations=['Nonoverlapping events are not an independently analyzed release.',
                     'Calibration and cosmology contract still requires qualification.'])
    target = ROOT / 'data/derived/gw-mdr-o4-v1/membership.json'
    encoded = json.dumps(report, indent=2) + '\n'
    if target.exists():
        assert target.read_text() == encoded, 'Membership replay mismatch'
    else:
        target.write_text(encoded)
    print(json.dumps(dict(old=len(old), new=len(new), excluded=excluded,
                          old_byte_identical=sum(r['identical'] for r in comparisons),
                          gzip_eof_crc_check='PASS', replay='PASS')))


if __name__ == '__main__':
    main()
