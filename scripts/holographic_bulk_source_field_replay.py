#!/usr/bin/env python3
"""Replay the frozen source-field report using its JSON wire types."""

import json

import holographic_bulk_source_field as field
from holographic_report_replay import verify


def json_types(value):
    return json.loads(json.dumps(value))


def main():
    saved = json.loads(field.OUT.read_text())
    fresh = json_types(field.make_report())
    verify(saved,fresh)
    print('Full source-field replay matches, including frozen provenance')
    print(json.dumps(fresh['gates'],indent=2))
    if not fresh['all_gates_pass']:
        raise SystemExit('Scientific gates failed; saved report unchanged')


if __name__ == '__main__':
    main()
