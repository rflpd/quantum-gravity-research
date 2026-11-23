#!/usr/bin/env python3
"""Read-only integrity audit of the free continuation and string benchmark batch."""
import argparse, datetime, hashlib, json, platform
from pathlib import Path


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',required=True)
    args=parser.parse_args()
    root=Path(__file__).resolve().parents[1]
    out=root/args.output
    out.parent.mkdir(parents=True,exist_ok=True)
    cache={};records=[]
    def sha(p):
        p=p.resolve()
        if p not in cache:
            h=hashlib.sha256()
            with p.open('rb') as f:
                for block in iter(lambda:f.read(1048576),b''):h.update(block)
            cache[p]=h.hexdigest()
        return cache[p]
    def check(p,expected,origin):
        actual=sha(p)
        records.append(dict(path=str(p.relative_to(root)),origin=origin,expected=expected,
                            actual=actual,matches=actual==expected))
    folders=['holographic-bulk-scalar-spectral-v1','holographic-bulk-scalar-realtime-v1',
             'quantum-gravity-string-benchmark-20261024']
    dispositions=[];inventory=[]
    with out.open('x') as writer:
        for folder,count in zip(folders,(10,6,6)):
            base=root/'data/derived'/folder
            report=json.loads((base/'report.json').read_text())
            gates=report.get('gates',report.get('checks'))
            dispositions.append(dict(folder=folder,gate_count=len(gates),expected_count=count,
                                     all_pass=report['all_pass'] and all(gates.values()) and len(gates)==count))
            for p,v in report['inputs'].items():check(root/p,v,folder+':input')
            for p,v in report.get('artifacts',{}).items():check(base/p,v,folder+':artifact')
            for p in sorted(base.rglob('*')):
                if p.is_file():inventory.append(dict(path=str(p.relative_to(root)),bytes=p.stat().st_size,sha256=sha(p)))
        base=root/'data/raw/quantum-gravity-strategy-string-20261024'
        manifest=json.loads((base/'manifest.json').read_text())
        check(base/manifest['file'],manifest['sha256'],'primary HTML retrieval manifest')
        check(root/'data/derived/quantum-gravity-string-benchmark-20261024/script.py',
              sha(root/'scripts/quantum_gravity_string_benchmark.py'),'string benchmark script snapshot')
        docs=['docs/holographic_bulk_mean_monopole_review_20261024.md',
              'docs/holographic_bulk_ads3_sewing_review_20261024.md',
              'docs/holographic_bulk_scalar_spectral_review_20261024.md',
              'docs/holographic_bulk_scalar_spectral_review_addendum_20261024.md',
              'docs/quantum_gravity_resource_review_20261024.md',
              'docs/quantum_gravity_resource_decision_20261024.md',
              'docs/holographic_bulk_scalar_modular_transport_next_20261024.md']
        frozen={p:sha(root/p) for p in docs}
        result=dict(timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                    scope='Integrity and recorded gate audit only; no new physics validation.',
                    all_pass=all(r['matches'] for r in records) and all(r['all_pass'] for r in dispositions),
                    hash_record_count=len(records),unique_files_hashed=len(cache),hash_records=records,
                    dispositions=dispositions,artifact_count=len(inventory),
                    artifact_bytes=sum(p['bytes'] for p in inventory),artifacts=inventory,
                    reviews_and_next_proposal_sha256=frozen,python=platform.python_version(),
                    script_sha256=sha(Path(__file__)))
        json.dump(result,writer,indent=2);writer.write('\n')
    print(json.dumps({k:result[k] for k in ['all_pass','hash_record_count','unique_files_hashed','artifact_count','artifact_bytes']}))
    raise SystemExit(0 if result['all_pass'] else 1)


if __name__=='__main__':main()
