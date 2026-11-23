"""Static provenance checks only; never execute released analysis code."""
import ast
import json
import numpy as np
from pulsar_sep_stage import ROOT, digest
from pulsar_sep_release_state_capture import OUT


def audit():
    receipt = json.loads((OUT / 'source-receipt.json').read_text())
    saves = []
    paths = None
    for item in receipt['files']:
        source = OUT / item['local']
        if digest(source) != item['sha256']:
            raise ValueError('Source changed')
        tree = ast.parse(source.read_text())
        for node in ast.walk(tree):
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in ('savez', 'savez_compressed'):
                saves.append(dict(member=item['member'], line=node.lineno,
                                  call=ast.unparse(node), keys=[kw.arg for kw in node.keywords]))
            if item['member'] == 'Analysis/Synthesis/collect.py' and isinstance(node, ast.Assign):
                if any(isinstance(t, ast.Name) and t.id == 'paths' for t in node.targets):
                    paths = ast.literal_eval(node.value)
    if paths is None or paths['PL3GR'] != '../MCMC-PL3GR/run.8708-FINAL/':
        raise ValueError('Collector mapping differs')
    collect = (OUT / 'source-04.txt').read_text()
    if 'parfile-max-postfit2' not in collect or 'residuals-max_' not in collect:
        raise ValueError('Expected copy mapping missing')
    reference = ROOT / 'data/derived/pulsar-sep-residual-v1/PL3GR-max-bestfit.npz'
    with np.load(reference, allow_pickle=False) as data:
        fields = {k: dict(shape=list(data[k].shape), dtype=str(data[k].dtype)) for k in data.files}
    return dict(source_files=len(receipt['files']), numpy_save_calls=saves,
                collector_run_directory=paths['PL3GR'],
                collected_parameter_source=paths['PL3GR']+'parfile-max-postfit2',
                collected_residual_source=paths['PL3GR']+'residuals-max_PL3GR.npz',
                reference_arrays=fields, reference_sha256=digest(reference),
                staged_parameter_sha256=digest(ROOT / '.tools/pulsar-baseline-v1/model.par'),
                author_declares_correspondence=True, exact_evaluation_state_identity_proven=False,
                author_mismatch_proven=False, author_code_executed=False,
                discovery=False)


if __name__ == '__main__':
    result = audit()
    with (OUT / 'audit.json').open('x') as stream:
        json.dump(result, stream, indent=2)
        stream.write('\n')
    print(json.dumps(result, indent=2))
