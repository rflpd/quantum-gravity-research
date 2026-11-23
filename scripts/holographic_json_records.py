"""JSON records for scientific scalar metadata; arrays belong in separate files."""
import json
import numpy as np


def scalar(value):
    if isinstance(value, np.generic):
        return value.item()
    raise TypeError('Unsupported scientific JSON metadata: '+type(value).__name__)


def encode(value):
    return json.dumps(value, indent=2, allow_nan=False, default=scalar)+'\n'


def write(path, value):
    # Encode BEFORE creating the exclusive output. Unsupported/nonfinite
    # metadata cannot leave a misleading truncated record at this step.
    text = encode(value)
    with path.open('x') as stream:
        stream.write(text)


def show(value):
    print(encode(value), end='')
