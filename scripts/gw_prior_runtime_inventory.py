"""Record effective package resolution, including shadowed overlay distributions."""
import importlib.metadata as metadata
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
target=ROOT/'data/derived/gw-prior-runtime-v1/effective_environment.json'
if target.exists():
    raise RuntimeError('Immutable inventory exists')
rows=[]
for name in sorted({d.metadata['Name'] for d in metadata.distributions()}):
    d=metadata.distribution(name)
    rows.append(dict(name=name,version=d.version,location=str(d.locate_file(''))))
import bilby, numpy, scipy, astropy, h5py
result=dict(prefix=sys.prefix,resolved_distributions=rows,
    imported_modules={m.__name__:dict(version=m.__version__,file=m.__file__)
                      for m in (bilby,numpy,scipy,astropy,h5py)},
    note='Authoritative resolution: original result runtime_versions enumerates distributions and can report shadowed base versions.')
target.write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result['imported_modules'],indent=2))
