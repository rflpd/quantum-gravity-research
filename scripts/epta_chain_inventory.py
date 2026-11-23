"""Inspect chain schema without assigning burn-in or posterior significance."""
import hashlib
import json
from pathlib import Path
import tarfile

import numpy as np


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/epta-dr2new-powerlaw-v1'
    payload = raw / 'hd_pl.tar.gz'
    receipt = json.loads((raw / 'receipt.json').read_text())
    assert hashlib.sha256(payload.read_bytes()).hexdigest() == receipt['sha256']
    with tarfile.open(payload) as archive:
        parameters = archive.extractfile('hd_pl/pars.txt').read().decode().splitlines()
        chain = np.loadtxt(archive.extractfile('hd_pl/chain_1.txt'))
    assert chain.ndim == 2 and len(parameters) == len(set(parameters))
    assert chain.shape[1] >= len(parameters)
    assert np.isfinite(chain[:, :len(parameters)]).all()
    indices = {name: parameters.index(name) for name in ('gw_hd_gamma', 'gw_hd_log10_A')}
    result = dict(shape=list(chain.shape), parameter_count=len(parameters),
                  gw_parameter_columns=indices,
                  unlabeled_trailing_columns=chain.shape[1]-len(parameters),
                  pulsars_with_named_noise_parameters=sorted({p.split('_')[0] for p in parameters if p.startswith('J')}),
                  burnin_status='unqualified', posterior_summary_computed=False,
                  source_sha256=receipt['sha256'])
    out = root / 'data/derived/epta-chain-inventory-v1'
    out.mkdir(exist_ok=False)
    (out / 'inventory.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
