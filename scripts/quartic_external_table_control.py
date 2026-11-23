#!/usr/bin/env python3
"""Recover one pinned LFS table and compare only its zero-spin axial entry."""

import argparse
import csv
from datetime import datetime, timezone
import io
import json
from pathlib import Path
from urllib.request import urlopen

from geometry_bridge_benchmark import ROOT,digest

POINTER=ROOT/'data/raw/pyring-implementation-inventory-v1/EFT_QNMs__pyRing__data__NR_data__EFT_coefficients_quartic_1_minus.txt'
POINTER_HASH='68a9162df3ae28afa3adc77cddfbef489f69e5820378a7ab81a3b8655598772e'
URL='https://git.ligo.org/lscsoft/pyring/-/raw/a4b1cc7c1a2d8fbec0e88730081eddfac8c05b81/pyRing/data/NR_data/EFT_coefficients_quartic_1_minus.txt'
OUT=ROOT/'data/raw/quartic-external-table-control-v1'
PAYLOAD=OUT/'quartic_1_minus.txt'
RECEIPT=OUT/'quartic_1_minus.receipt.json'


def expected_payload():
    raw=POINTER.read_bytes()
    if digest(raw)!=POINTER_HASH:
        raise ValueError('Pinned LFS pointer changed')
    lines=raw.decode().splitlines()
    if len(lines)!=3 or lines[0]!='version https://git-lfs.github.com/spec/v1':
        raise ValueError('Unexpected LFS pointer format')
    if not lines[1].startswith('oid sha256:') or not lines[2].startswith('size '):
        raise ValueError('Missing LFS metadata')
    return lines[1].removeprefix('oid sha256:'),int(lines[2].removeprefix('size '))


def verify_payload(raw,expected,size):
    if len(raw)!=size or digest(raw)!=expected:
        raise ValueError('Payload does not match pinned LFS identity')


def load_table(fetch=False):
    expected,size=expected_payload()
    if not PAYLOAD.exists():
        if not fetch:
            raise FileNotFoundError('Run with --fetch to acquire the pinned table')
        with urlopen(URL,timeout=30) as response:
            raw=response.read(4097)
            final_url=response.url
        verify_payload(raw,expected,size)
        OUT.mkdir(parents=True,exist_ok=True)
        PAYLOAD.write_bytes(raw)
        RECEIPT.write_text(json.dumps({'url':URL,'final_url':final_url,'sha256':expected,'bytes':size,
                           'pointer_sha256':POINTER_HASH,'retrieved_utc':datetime.now(timezone.utc).isoformat()},indent=2)+'\n')
    raw=PAYLOAD.read_bytes()
    verify_payload(raw,expected,size)
    receipt=json.loads(RECEIPT.read_text())
    if receipt['sha256']!=expected or receipt['bytes']!=size or receipt['url']!=URL:
        raise ValueError('Payload receipt mismatch')
    rows=list(csv.DictReader(io.StringIO(raw.decode()),delimiter='\t'))
    selected=[r for r in rows if tuple(int(r[k]) for k in ('l','m','n'))==(2,2,0)]
    if len(selected)!=1:
        raise ValueError('Expected exactly one 220 row')
    row=selected[0]
    return complex(float(row['om_r_0']),float(row['om_i_0'])),receipt


def calculate(fetch=False):
    reference,receipt=load_table(fetch)
    path=ROOT/'data/derived/quartic-horizon-refinement-v1/report.json'
    upstream=json.loads(path.read_text())
    if digest((ROOT/'scripts/quartic_horizon_refinement.py').read_bytes())!=upstream['script_sha256']:
        raise ValueError('Upstream calculation changed')
    for name,expected in upstream['dependencies'].items():
        if digest((ROOT/'scripts'/name).read_bytes())!=expected:
            raise ValueError(f'Upstream dependency changed: {name}')
    rows=[]
    for row in upstream['rows']:
        # Source action -C^2/Lambda^6 gives canonical alpha1=-b1, no fitted factor.
        value=-complex(*row['derivative'])
        difference=value-reference
        rows.append({'variant':row['variant'],'step':row['step'],'canonical_derivative':[value.real,value.imag],
                     'difference':[difference.real,difference.imag],
                     'matches_six_decimal_rounding':abs(difference.real)<=5e-7 and abs(difference.imag)<=5e-7})
    return {'status':'QUARTIC_RESPONSE_CORROBORATED_BY_PINNED_EXTERNAL_FIT_TABLE',
            'script_sha256':digest(Path(__file__).read_bytes()),'upstream_report_sha256':digest(path.read_bytes()),
            'receipt':receipt,'zero_spin_table_value':[reference.real,reference.imag],
            'primary_paper_crosscheck':'https://arxiv.org/html/2307.07431v2',
            'conversion':'canonical alpha1=-b1 for M_BH=1; multiply the source derivative by -1',
            'rows':rows,'all_checks_pass':upstream['all_checks_pass'] and all(r['matches_six_decimal_rounding'] for r in rows),
            'older_printed_fractional_comparison_resolved':False,
            'physical_heavy_field_m4_shift':None,'new_physics_claim':False,
            'limitations':['Table is a spin-polynomial fit; agreement with rounding is not an exact spectral error bound.',
                           'Only its zero-spin 220 axial entry is checked; no high-spin or overtone validation.',
                           'No execution of downloaded author code and no author-confirmed correction.',
                           'Full scalar-loop next-order matching remains unfinished.']}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    args=parser.parse_args()
    result=calculate(args.fetch)
    out=ROOT/'data/derived/quartic-external-table-control-v1/report.json'
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'report':str(out.relative_to(ROOT)),'all_checks_pass':result['all_checks_pass']}))
    if not result['all_checks_pass']:
        raise AssertionError('External table comparison failed; result retained')
