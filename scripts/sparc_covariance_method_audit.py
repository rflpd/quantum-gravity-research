"""Static notebook inventory and algebra sanity checks; no author code execution."""
import ast
import hashlib
import json
from pathlib import Path
import numpy as np


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root/'data/raw/sparc-posti-notebook-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for row in receipts:
        assert 'error' not in row
        assert hashlib.sha256((raw/row['name']).read_bytes()).hexdigest()==row['sha256']
    notebook = json.loads((raw/'notebook.ipynb').read_text())
    inventory = []
    for index,cell in enumerate(notebook['cells']):
        if cell['cell_type']!='code':
            continue
        source = ''.join(cell['source'])
        if not any(name in source for name in ('def jax_fc','def jax_vmod','def model','def build_gp')):
            continue
        tree = ast.parse(source)
        inventory.append(dict(cell_index=index,sha256=hashlib.sha256(source.encode()).hexdigest(),
            functions=[node.name for node in tree.body if isinstance(node,ast.FunctionDef)]))
    x = np.array([.01,.1,1.,10.])
    standard_nfw = np.log1p(x)-x/(1+x)
    rendered_nfw = (np.log1p(x)-x)/(1+x)
    result = dict(notebook_receipts=receipts,static_inventory=inventory,
        numerical_checks=dict(x=x.tolist(),standard_nfw=standard_nfw.tolist(),
            article_html_rendered_nfw=rendered_nfw.tolist(),
            stellar_velocity_squared_at_ml_half=dict(linear_ml=.5,squared_ml=.25),
            gaussian_logbase=dict(chi_square=2.,natural_log_without_constants=-1.,
                                 base10_log_without_constants=float(-1/np.log(10)))),
        conclusion='Rendered article formulas require code/PDF crosscheck; no claim that author computations used these forms',
        code_executed=False)
    out = root/'data/derived/sparc-covariance-method-audit-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result['numerical_checks'],indent=2))


if __name__=='__main__':
    main()
