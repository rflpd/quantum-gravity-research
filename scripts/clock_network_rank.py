"""Metadata-only network rank and unrestricted clock-nuisance control."""
from decimal import Decimal, localcontext
import hashlib
import json
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main():
    source = ROOT/'data/raw/clock-network-2023-v1/metadata.json'
    records = [r['parsed'][0] for r in json.loads(source.read_text())]
    records = [r for r in records if 'PTB_Sr3' not in r['name']]
    pairs = [r['name'].split('-') for r in records]
    nodes = sorted({n for pair in pairs for n in pair})
    incidence = np.zeros((len(pairs), len(nodes)))
    deviations = []
    with localcontext() as ctx:
        ctx.prec = 60
        for i, (row, (b, a)) in enumerate(zip(records, pairs)):
            incidence[i, nodes.index(b)] = 1
            incidence[i, nodes.index(a)] = -1
            nu_b, nu_a = Decimal(row['nu0B']), Decimal(row['nu0A'])
            rho = Decimal(row['numrhoBA'])/Decimal(row['denrhoBA'])
            deviations.append(str(abs(rho*nu_a/nu_b-1)))
    species = {'INRIM_ITYb1':'Yb', 'NPL_Sr1':'Sr', 'NPL_YbE3':'YbE3',
               'PTB_Yb1E2_CombYb':'YbE2', 'PTB_Yb_CombKnoten':'YbE3', 'SYRTE_Hg':'Hg'}
    labels = sorted(set(species.values()))
    assignment = np.array([[float(species[n] == label) for label in labels] for n in nodes])
    response = incidence@assignment
    left, singular, _ = np.linalg.svd(incidence, full_matrices=True)
    rank = int(np.linalg.matrix_rank(incidence))
    closure = left[:, rank:]
    assert rank == len(nodes)-1
    np.testing.assert_allclose(incidence@np.ones(len(nodes)), 0, atol=0)
    np.testing.assert_allclose(closure.T@incidence, 0, atol=1e-14)
    residual = response-incidence@np.linalg.lstsq(incidence, response, rcond=None)[0]
    assert np.max(abs(residual)) < 1e-14
    # This is an illustrative noise model, not a measured covariance.
    shared_covariance = incidence@incidence.T
    assert np.linalg.matrix_rank(shared_covariance) == rank
    assert max(Decimal(d) for d in deviations) < Decimal('1e-25')
    result = {'scope':'Synchronous normalized fractional node differences; graph upper bound, not actual simultaneous coverage or instrument model',
              'nodes':nodes, 'pairs':[r['name'] for r in records],
              'incidence':incidence.tolist(), 'rank':rank,
              'closure_dimension':int(closure.shape[1]),
              'species_order':labels, 'species_assignment':assignment.tolist(),
              'species_difference_rank':int(np.linalg.matrix_rank(response)),
              'max_nominal_ratio_relative_deviation':str(max(Decimal(d) for d in deviations)),
              'max_unrestricted_clock_nuisance_residual':float(np.max(abs(residual))),
              'unit_independent_node_noise_edge_covariance':shared_covariance.tolist(),
              'closure_basis':closure.tolist(),
              'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
              'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    out = ROOT/'data/derived/clock-network-rank-v1'
    out.mkdir(exist_ok=False)
    (out/'checks.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ['incidence','species_assignment','unit_independent_node_noise_edge_covariance','closure_basis']},indent=2))


if __name__ == '__main__':
    main()
