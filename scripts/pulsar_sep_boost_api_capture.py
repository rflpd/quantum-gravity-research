"""Freeze the historical and installed constructor definitions for an API audit."""
import hashlib
import json
from pathlib import Path
from urllib.request import urlopen
from pulsar_sep_stage import ROOT

OUT = ROOT / 'data/derived/pulsar-sep-boost-api-v1'
URL = ('https://raw.githubusercontent.com/boostorg/odeint/boost-1.55.0/'
       'include/boost/numeric/odeint/stepper/bulirsch_stoer_dense_out.hpp')


def main():
    if OUT.exists():
        raise FileExistsError('Preserve provenance')
    with urlopen(URL, timeout=30) as response:
        historical = response.read(200001)
        headers = dict(response.headers)
    if not 10000 < len(historical) < 200000:
        raise ValueError('Unexpected source size')
    installed_path = Path('/usr/include/boost/numeric/odeint/stepper/bulirsch_stoer_dense_out.hpp')
    installed = installed_path.read_bytes()
    if b'bool control_interpolation = false )' not in historical or b'time_type max_dt' in historical:
        raise ValueError('Historical signature unexpected')
    if b'time_type max_dt = static_cast<time_type>(0)' not in installed:
        raise ValueError('Installed signature unexpected')
    OUT.mkdir()
    files = {'boost-1.55.0.hpp': historical, 'installed.hpp': installed,
             'installed-version.hpp': Path('/usr/include/boost/version.hpp').read_bytes()}
    for name, data in files.items():
        with (OUT / name).open('xb') as stream:
            stream.write(data)
    result = dict(url=URL, response_headers=headers, installed_path=str(installed_path),
                  hashes={name: hashlib.sha256(data).hexdigest() for name, data in files.items()},
                  historical_fifth_parameter='control_interpolation',
                  installed_fifth_parameter='max_dt', installed_sixth_parameter='control_interpolation',
                  publication_environment_identical=False, numerical_impact_measured=False)
    with (OUT / 'checks.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
