"""Conditional printed-input rounding audit with shared-radius feasibility."""
import hashlib
import io
import json
from pathlib import Path
import zipfile

import numpy as np
from astropy import units as u
from astropy.table import Table
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching


def feasible_radius(radius_bounds, numerator_low, numerator_high, g_low, g_high):
    """Existence of one radius satisfying both positive acceleration cells."""
    if radius_bounds[0] <= 0 or np.any(g_low <= 0):
        raise ValueError('Positive radius and target accelerations required')
    lower = np.maximum(radius_bounds[0], np.max(numerator_low/g_high, axis=-1))
    upper = np.minimum(radius_bounds[1], np.min(numerator_high/g_low, axis=-1))
    return lower <= upper


def input_bounds(row):
    # All relevant Table 2 fields declare two digits after the decimal point.
    half = .005
    components = row[3:6]
    low, high = components-half, components+half
    force_low = np.sum(low*np.abs(low)*[1., .5, .7])
    force_high = np.sum(high*np.abs(high)*[1., .5, .7])
    if row[1] <= half:
        raise ValueError('Velocity interval crosses zero')
    conversion = ((u.km/u.s)**2/u.kpc).to(u.m/u.s**2)
    return ((row[0]-half, row[0]+half),
            np.array([force_low, (row[1]-half)**2])*conversion,
            np.array([force_high, (row[1]+half)**2])*conversion)


def main():
    root = Path(__file__).resolve().parents[1]
    raw = root / 'data/raw/sparc-source-gate-v1'
    receipts = json.loads((raw/'receipts.json').read_text())
    for item in receipts:
        assert hashlib.sha256((raw/item['name']).read_bytes()).hexdigest() == item['sha256']
    selection_path = root/'data/derived/sparc-selection-v1/selection.json'
    selection = json.loads(selection_path.read_text())
    rar = Table.read(raw/'RAR.mrt', format='ascii.cds')
    log_values = np.column_stack([rar['gbar'], rar['gobs']])
    g_low, g_high = 10**(log_values-.005), 10**(log_values+.005)
    records, edge_rows, edge_cols = [], [], []
    with zipfile.ZipFile(raw/'Rotmod_LTG.zip') as archive:
        for galaxy in selection['membership']:
            data = np.loadtxt(io.BytesIO(archive.read(galaxy['galaxy']+'_rotmod.dat')))
            for index in galaxy['retained_row_indices']:
                bounds = input_bounds(data[index])
                candidates = np.flatnonzero(feasible_radius(*bounds, g_low, g_high))
                edge_rows.extend([len(records)]*len(candidates))
                edge_cols.extend(candidates.tolist())
                records.append(dict(galaxy=galaxy['galaxy'], row_index=index,
                                    possible_published_indices=candidates.tolist()))
    graph = csr_matrix((np.ones(len(edge_rows)), (edge_rows, edge_cols)),
                       shape=(len(records), len(rar)))
    matching = maximum_bipartite_matching(graph, perm_type='column')
    assert len(matching) == len(records)
    assigned = matching[matching >= 0]
    assert len(set(assigned)) == len(assigned)
    for row, target in enumerate(matching):
        if target >= 0:
            assert int(target) in records[row]['possible_published_indices']
    result = dict(reconstructed_rows=len(records), published_rows=len(rar),
                  matched_capacity=len(assigned), edges=len(edge_rows),
                  reconstructed_without_candidates=int(np.sum(graph.getnnz(axis=1) == 0)),
                  published_without_candidates=int(np.sum(graph.getnnz(axis=0) == 0)),
                  reconstructed_multiple_candidates=int(np.sum(graph.getnnz(axis=1) > 1)),
                  published_multiple_candidates=int(np.sum(graph.getnnz(axis=0) > 1)),
                  unmatched_reconstructed_indices=np.flatnonzero(matching < 0).tolist(),
                  unmatched_published_indices=sorted(set(range(len(rar)))-set(assigned.tolist())),
                  one_maximum_matching=matching.tolist(), membership=records,
                  inputs=receipts,
                  selection_sha256=hashlib.sha256(selection_path.read_bytes()).hexdigest(),
                  assumptions='Independent closed half-last-digit intervals; common radius; fixed selection and M/L; not physical errors or identities')
    out = root/'data/derived/sparc-rounding-v1'
    out.mkdir(exist_ok=False)
    (out/'results.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in
                      ('membership','one_maximum_matching','inputs')}, indent=2))


if __name__ == '__main__':
    main()
