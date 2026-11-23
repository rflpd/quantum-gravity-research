"""Read selected configuration strings, never evaluate serialized priors."""
import hashlib
import json
from pathlib import Path
import h5py

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data/raw/gw-birefringence-member-v1'


def main():
    receipt = json.loads((RAW / 'receipt.json').read_text())
    with (RAW / 'event.h5').open('rb') as stream:
        assert hashlib.file_digest(stream, 'sha256').hexdigest() == receipt['member_sha256']
    base = 'ssb_kv5_rerun_v1/'
    paths = [base+'priors/analytic/'+name for name in ('kv5', 'luminosity_distance')]
    paths += [base+'config_file/config/'+name for name in
              ('frequency-domain-source-model', 'conversion-function', 'waveform-approximant',
               'prior-dict', 'extra-waveform-kwargs')]
    values = {}
    with h5py.File(RAW / 'event.h5', 'r') as handle:
        for path in paths:
            if path in handle:
                dataset = handle[path]
                assert dataset.size < 10 and dataset.dtype.itemsize < 65536
                values[path] = [v.decode() if isinstance(v, bytes) else str(v) for v in dataset[()]]
            else:
                values[path] = None
    result = dict(member_sha256=receipt['member_sha256'], metadata=values,
                  caveat='One released run only; mapping to curated coefficient fields unverified')
    dest = ROOT / 'data/derived/gw-birefringence-v1/member_metadata.json'
    encoded = json.dumps(result, indent=2)+'\n'
    if dest.exists():
        assert dest.read_text() == encoded
        print('Metadata replay PASS')
    else:
        dest.write_text(encoded)
    print(encoded)


if __name__ == '__main__':
    main()
