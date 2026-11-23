"""Offline catalog/provenance audit. No astrophysical inference or remote imports."""
import argparse
import ast
from collections import Counter
import hashlib
import importlib.metadata
import json
from pathlib import Path
import platform
import shutil
import unittest

from gw_input_audit import ROOT, RAW, INDEX, CAP, sha

OUT = ROOT/'data/derived/gw-input-audit-v1'
CAT = 'GWTC5_235_CBC_NO_GW170817_IFAR4-Stable_Release-6.json'


def read(name):
    return json.loads((RAW/name).read_text())


def verify_sources():
    index = json.loads(INDEX.read_text())
    assert sum(r['bytes'] for r in index['sources']) == index['new_source_bytes'] <= CAP
    assert index['cumulative_source_bytes'] == 2317505607+index['new_source_bytes']
    assert set(p.name for p in RAW.iterdir()) == {r['file'] for r in index['sources']}
    for row in index['sources']:
        data = (RAW/row['file']).read_bytes()
        assert len(data) == row['bytes'] and sha(data) == row['sha256']
        if row['publisher_checksum']:
            algo, expected = row['publisher_checksum'].split(':')
            assert hashlib.new(algo, data).hexdigest() == expected
    return index


def build_manifest():
    records = [read(n) for n in ('pe_part1.json', 'pe_part2.json', 'gwtc4_pe.json',
                                 'gwtc21_pe.json')]
    records.append(next(r for r in read('gwtc3_versions.json')['hits']['hits']
                        if r['id'] == 8177023))
    files = [(r, f) for r in records for f in r['files']]
    events = read(CAT)
    rows = []
    for event, item in sorted(events.items()):
        matches = [(r, f) for r, f in files if f['checksum'] == 'md5:'+item['md5PEfile']]
        if len(matches) != 1:
            raise ValueError(f'{event}: expected one checksum match, got {len(matches)}')
        record, f = matches[0]
        if event not in f['key']:
            raise ValueError('Event/checksum identity disagreement')
        rows.append(dict(event=event, run=item['run'], event_type=item['event_type'],
            far=item['far'], far_unit=item['far_unit'], use_event=item['use_event'],
            samples_field=item['samples_field'], file=f['key'], bytes=f['size'],
            checksum=f['checksum'], url=f['links']['self'], record_id=record['id'],
            license=record['metadata'].get('license'),
            catalog_prior_label=item.get('PEprior_kind'),
            prior_status='HDF_PRIOR_NOT_INSPECTED', calibration_status='HDF_NOT_INSPECTED',
            payload_downloaded=False))
    old = read('gwtc3_pe.json')
    old_md5 = {f['checksum'] for f in old['files']}
    injection = next(f for f in read('injections.json')['files']
                     if f['key'].startswith('mixture-semi_o1_o2') and '-polar_spins_' in f['key'])
    release_path = ROOT/'data/raw/target-selection-v1/cosmology_release.json'
    release = json.loads(release_path.read_text())
    reference = next(f for f in release['files'] if f['key']=='icarogw_fullpop_spectral.json')
    result = dict(status='INPUT_INVENTORY_COMPLETE_BASELINE_BLOCKED', events=rows,
        count=len(rows), runs=dict(Counter(r['run'] for r in rows)),
        full_event_container_bytes=sum(r['bytes'] for r in rows),
        explicit_prior_labels=sum(r['catalog_prior_label'] is not None for r in rows),
        latest_gwtc3_record_inspected=old['id'],
        gwtc3_catalog_checksums_not_in_latest=sum(r['run']=='O3b' and r['checksum'] not in old_md5 for r in rows),
        injection_candidate=injection, injection_used_by_authors_exactly_verified=False,
        reference_output=reference, reference_payload_downloaded=False,
        full_container_plus_injection_reference_bytes=sum(r['bytes'] for r in rows)+injection['size']+reference['size'],
        subset_payload_bytes=None, sampler_runtime_seconds=None,
        icarogw_inspected_commit=read('icarogw_tree.json')['sha'],
        gwcosmo_inspected_commit=read('gwcosmo_commit.json')['id'],
        author_production_commits_verified=False,
        cached_release_sha256=sha(release_path.read_bytes()),
        source_index_sha256=sha(INDEX.read_bytes()))
    return result


class Tests(unittest.TestCase):
    def test_source_integrity(self):
        verify_sources()

    def test_catalog(self):
        events = read(CAT)
        larger = read('GWTC5_236_IFAR4-Stable_Release-6.json')
        self.assertEqual(len(events), 235)
        self.assertEqual(set(larger)-set(events), {'GW170817_124104'})
        self.assertEqual(set(events)-set(larger), set())
        self.assertNotIn('GW231123_135430', events)
        for row in events.values():
            self.assertEqual(row['far_unit'], 'inverse year')
            self.assertLess(row['far'], .25)
            self.assertIn(row['use_event'], (True, 'True'))

    def test_all_events_resolve(self):
        result = build_manifest()
        self.assertEqual(result['count'], 235)
        self.assertEqual(result['gwtc3_catalog_checksums_not_in_latest'], 22)
        self.assertTrue(all(not r['payload_downloaded'] for r in result['events']))

    def test_reference_mapping_without_execution(self):
        tree = ast.parse((RAW/'result_path.py').read_text())
        assignment = next(n for n in tree.body if isinstance(n, ast.Assign)
                          and any(isinstance(t, ast.Name) and t.id=='results' for t in n.targets))
        mapping = ast.literal_eval(assignment.value)
        self.assertEqual(mapping['icarogw_PROD']['spectral_LCDM_multipop'],
                         build_manifest()['reference_output']['key'])

    def test_replay(self):
        self.assertEqual(json.loads((OUT/'manifest.json').read_text()), build_manifest())
        execution = json.loads((OUT/'execution.json').read_text())
        for name, digest in execution['local_code_sha256'].items():
            self.assertEqual(sha((ROOT/name).read_bytes()), digest)


def main():
    verify_sources()
    if (OUT/'manifest.json').exists():
        raise RuntimeError('Immutable output exists; use --test')
    result = build_manifest()
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT/'manifest.json').write_text(json.dumps(result, indent=2)+'\n')
    packages = {}
    for name in ('icarogw','gwcosmo','bilby','mhealpy','ligo.skymap','mpmath',
                 'seaborn','nessai-bilby','h5py','fsspec'):
        try:
            packages[name] = importlib.metadata.version(name)
        except importlib.metadata.PackageNotFoundError:
            packages[name] = None
    execution = dict(python=platform.python_version(), packages=packages,
        disk_free_bytes=shutil.disk_usage(ROOT).free,
        local_code_sha256={str(p.relative_to(ROOT)):sha(p.read_bytes()) for p in
                           (Path(__file__), ROOT/'scripts/gw_input_audit.py')},
        new_source_bytes=verify_sources()['new_source_bytes'],
        cumulative_source_bytes=verify_sources()['cumulative_source_bytes'])
    (OUT/'execution.json').write_text(json.dumps(execution, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='events'}, indent=2))
    print(json.dumps(execution, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--test', action='store_true')
    args = parser.parse_args()
    if args.test:
        unittest.main(argv=['verify_gw_input_audit'])
    else:
        main()
