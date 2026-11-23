"""Aggregate checked source pieces without claiming the excluded tail is validated."""
import hashlib
import json
from pathlib import Path


def pair(z):
    return [z.real,z.imag]


def main():
    roots = ['direct-wave-startup-comparison-v1','direct-wave-interval-refined-comparison-v1',
             'direct-wave-nearhorizon-isem-n48-v2']
    refinement = Path('data/derived/direct-wave-isem-refinement-audit-v1/report.json')
    refinement_report = json.loads(refinement.read_text())
    assert refinement_report['gate_pass']
    for name,digest in refinement_report['hashes'].items():
        assert hashlib.sha256(Path(name).read_bytes()).hexdigest()==digest
    paths = [Path(__file__),refinement]
    reports = []
    for name in roots:
        path = Path('data/derived')/name/'report.json'
        report = json.loads(path.read_text())
        assert report['gate_pass']
        for filename,digest in report['hashes'].items():
            assert hashlib.sha256(Path(filename).read_bytes()).hexdigest()==digest
        paths.append(path)
        reports.append(report)
    fullpath = Path('data/derived/direct-wave-input-precision-v1/rebuilt_256.json')
    full = json.loads(fullpath.read_text())
    fullarrays = fullpath.with_suffix('.npz')
    assert hashlib.sha256(fullarrays.read_bytes()).hexdigest()==full['arrays_sha256']
    paths.extend([fullpath,fullarrays])
    rows = []
    for omega in (.5,-.5):
        cases = [next(r for r in report['rows'] if r['omega']==omega) for report in reports]
        independent = [complex(*r['integrals'][-1]) for r in cases]
        local = [complex(*r['local_integrals'][-1]) for r in cases]
        zi,zl = sum(independent),sum(local)
        difference = abs(zi-zl)
        envelope = sum(abs(a-b) for a,b in zip(independent,local))
        record = dict(omega=omega,independent_prefix=pair(zi),local_prefix=pair(zl),
                      absolute_prefix_difference=difference,
                      sum_absolute_segment_differences=envelope,
                      prefix_relative_difference=difference/abs(zl),
                      summed_quadrature_changes=sum(abs(complex(*r['integrals'][-1])-complex(*r['integrals'][0])) for r in cases))
        if omega==-.5:
            local_full = complex(*full['integral'])
            tail = local_full-zl
            record.update(local_full_reference=pair(local_full),inferred_local_missing_tail=pair(tail),
                          inferred_tail_over_full=abs(tail)/abs(local_full),
                          prefix_difference_over_local_full=difference/abs(local_full),
                          segment_difference_envelope_over_local_full=envelope/abs(local_full))
        rows.append(record)
    out = Path('data/derived/direct-wave-prefix-isem-audit-v1')
    out.mkdir(exist_ok=False)
    report = dict(rows=rows,component_reports=roots,cutoff_gap=1e-5,
                  complete_source_validated=False,
                  hashes={str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
                  scope='Aggregation of finite checked components, with retained endpoint rounding differences. Inferred tail uses a local full-source reference, not independent tail validation or a rigorous error bound.')
    (out/'report.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(rows),flush=True)


if __name__ == '__main__':
    main()

