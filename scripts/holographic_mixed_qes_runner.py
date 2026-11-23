#!/usr/bin/env python3
"""Serializer-only adapter for the frozen mixed QES pilot and its replay."""
import argparse
import json
from pathlib import Path

import numpy as np
import holographic_mixed_qes as calculation


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out', type=Path, default=calculation.ROOT/'data/derived/holographic-mixed-qes-v2')
    parser.add_argument('--workers', type=int, default=32)
    parser.add_argument('--replay', action='store_true')
    args = parser.parse_args()
    if not 1 <= args.workers <= 32:
        parser.error('workers must be in[1,32]')
    original_dumps, original_inputs = json.dumps, calculation.inputs
    def encode(value):
        if isinstance(value, np.generic):
            return value.item()
        raise TypeError(f'Unsupported JSON type: {type(value).__name__}')
    def dumps(value, **kwargs):
        return original_dumps(value, default=encode, **kwargs)
    def inputs():
        result = original_inputs()
        for path in (Path(__file__).resolve(), calculation.ROOT/'docs/holographic_mixed_qes_serialization_20261024.md'):
            result[str(path.relative_to(calculation.ROOT))] = calculation.sha(path)
        return result
    json.dumps, calculation.inputs = dumps, inputs
    try:
        return calculation.replay(args.out) if args.replay else calculation.run(args.out, args.workers)
    finally:
        json.dumps, calculation.inputs = original_dumps, original_inputs


if __name__ == '__main__':
    raise SystemExit(main())
