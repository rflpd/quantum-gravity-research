"""Parse retained notebooks and numeric fixtures without executing author code."""
import ast
import hashlib
import json
from pathlib import Path
import numpy as np


def main():
    root = Path(__file__).resolve().parents[1]
    source = root/'data/raw/gme-channel-sources-v1'
    receipts = json.loads((source/'receipts.json').read_text())
    for r in receipts['receipts']:
        if 'sha256' in r:
            assert hashlib.sha256((source/r['name']).read_bytes()).hexdigest()==r['sha256']
    notebooks = []
    for name in ('completely-positive-time-evolution.ipynb','positive-time-evolution.ipynb'):
        n = json.loads((source/name).read_text())
        imports, solvers, calls = set(),set(),[]
        for i,cell in enumerate(n['cells']):
            if cell['cell_type']!='code':
                continue
            tree = ast.parse(''.join(cell['source']))
            for node in ast.walk(tree):
                if isinstance(node,ast.Import):
                    imports.update(alias.name for alias in node.names)
                if isinstance(node,ast.ImportFrom):
                    imports.add(node.module)
                if isinstance(node,ast.Call):
                    function = ast.unparse(node.func)
                    calls.append(dict(cell=i,function=function))
                    for keyword in node.keywords:
                        if keyword.arg=='solver' and isinstance(keyword.value,ast.Constant):
                            solvers.add(keyword.value.value)
        notebooks.append(dict(name=name,python=n['metadata']['language_info']['version'],
            imports=sorted(imports),solvers=sorted(solvers),calls=calls,
            random_generation=any(c['function']=='np.random.normal' for c in calls),
            fixture_load=any(c['function']=='np.load' for c in calls),
            fixture_save=any(c['function']=='np.save' for c in calls)))
    states = np.load(source/'state_list-N-1000.npy',allow_pickle=False)
    assert states.shape==(1000,4,4) and np.isfinite(states).all()
    errors = dict(hermiticity=float(np.max(np.abs(states-states.conj().transpose(0,2,1)))),
        trace=float(np.max(np.abs(np.trace(states,axis1=1,axis2=2)-1))),
        idempotence=float(np.max(np.abs(states@states-states))),
        minimum_eigenvalue=float(np.linalg.eigvalsh(states).min()))
    assert max(errors[k] for k in ('hermiticity','trace','idempotence'))<1e-12
    assert errors['minimum_eigenvalue'] > -1e-12
    result = dict(commit=json.loads((source/'commit.json').read_text())['sha'],notebooks=notebooks,
        states=dict(shape=list(states.shape),dtype=str(states.dtype),checks=errors),
        verified_bytes=sum(r.get('bytes',0) for r in receipts['receipts']),
        author_code_executed=False,runner_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        receipt_sha256=hashlib.sha256((source/'receipts.json').read_bytes()).hexdigest())
    out = root/'data/derived/gme-channel-inventory-v1'
    out.mkdir(exist_ok=False)
    (out/'inventory.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='notebooks'}))


if __name__=='__main__':
    main()
