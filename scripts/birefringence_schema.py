"""Inspect the verified SSB HDF schema without loading posterior samples."""
import ast
import hashlib
import io
import json
from pathlib import Path
import tarfile

import h5py

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw-birefringence-v1'


def main():
    receipt = json.loads((RAW / 'inventory.json').read_text())
    with (RAW / 'SSB.tar.gz').open('rb') as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == receipt['sha256']
    with tarfile.open(RAW / 'SSB.tar.gz', 'r:gz') as archive:
        code = archive.extractfile('SSB/ssb_plots.py').read().decode()
        lists = {}
        for node in ast.parse(code).body:
            if isinstance(node, ast.Assign) and len(node.targets) == 1:
                target = node.targets[0]
                if isinstance(target, ast.Name) and target.id in ('o4a_evts', 'o4a_excluded'):
                    lists[target.id] = ast.literal_eval(node.value)
        member = archive.getmember('SSB/ssb_posterior_samples_GWTC-4.0.h5')
        assert member.size < 64*1024**2
        payload = archive.extractfile(member).read()
    schema = {}
    with h5py.File(io.BytesIO(payload), 'r') as handle:
        def inspect(name, obj):
            if isinstance(obj, h5py.Dataset):
                assert not obj.is_virtual and not obj.external
                schema[name] = dict(shape=list(obj.shape), dtype=str(obj.dtype),
                                    attribute_names=list(obj.attrs))
        handle.visititems(inspect)
        names = sorted(handle.keys())
        root_attrs = list(handle.attrs)
    requested = lists['o4a_evts']
    excluded = lists['o4a_excluded']
    selected = [name for name in requested if name not in excluded]
    assert len(set(requested)) == len(requested)
    assert set(selected) <= set(names)
    result = dict(archive_sha256=receipt['sha256'],
                  hdf_sha256=hashlib.sha256(payload).hexdigest(),
                  hdf_root_attribute_names=root_attrs, events=names,
                  selected_events=selected, excluded_events=excluded,
                  datasets=schema, sample_values_read=False,
                  selection_source='AST literals in released ssb_plots.py')
    out = ROOT / 'data/derived/gw-birefringence-v1'
    out.mkdir(exist_ok=True)
    destination = out / 'schema.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if destination.exists():
        assert destination.read_text() == encoded
        print('Exact schema replay PASS')
    else:
        destination.write_text(encoded)
    print(json.dumps(dict(events=len(names), selected=len(selected),
                         datasets=len(schema), root_attributes=root_attrs,
                         example=next(iter(schema.items())),
                         hdf_sha256=result['hdf_sha256']), indent=2))


if __name__ == '__main__':
    main()
