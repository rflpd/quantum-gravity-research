# Phase-dispersion density release acquired

2026-09-24. New qualification branch, not a discovery or production fit.
Scope: `gw_mdr_scope_20260924.md`. Previous turn made progress by deferring
the uncontrolled magnetic-BH calculation. Those closures are not reversed.

## Why this route

Reviewed the local hypothesis ledger and the prior three-target selection.
The old heuristic survival scores are not calibrated discovery probabilities.
GW phase dispersion is distinct from the closed amplitude-distance pilot.
The selected alpha0 phenomenology is E^2=(pc)^2+A0, with physical massive-graviton
branch A0=(m_g*c^2)^2>=0. A propagation constraint is not a complete theory of
massive gravity, proof of quantum gravity, or a new theoretical invention.

[Baka et al.2511.00497v2](https://arxiv.org/html/2511.00497v2) reanalyzes GWTC-3,
describes group-velocity parametrization, and reports calibration/window
postprocessing corrections and no GR violation. Its posterior-combination
formula includes prior factors. These are author results, not ours. The
GWTC-5 TGR landing page inspected lists different analyses and does not
establish availability of a GWTC-5 MDR product.

## Acquisition and grid checks

[Zenodo18789951](https://zenodo.org/records/18789951) provides probability-density
grids as two-row text files and a separate weighted-sample archive. Downloaded
only pdf.zip:94,846,535bytes. Publisher MD5 matches
8b61906fedd08ac0311fe686d8f6e857; local SHA256
5365387cc36c7fc2fab718b7b0ee51c939d420ba55ff37a12e2ec3e8c3296037.
Metadata5991bytes retained with hash and timestamp in
`data/raw/gw-mdr-v1/receipt.json`. No10.8GB sample download.

Archive inventory has516 entries and238,731,775 uncompressed bytes.
No extractall used. Only43 alpha0 members (21,737,170 uncompressed bytes)
were read into memory; no other exponent or mass-density values inspected.
All grids have two rows, finite entries, strictly increasing x, nonnegative
density and support straddling zero. Largest trapezoid normalization deviation
from1 is0.00018434824; largest endpoint density/peak is0.0033340971.
Endpoints are not necessarily exact physical-prior boundaries. These checks
do not establish posterior accuracy, tail completeness or calibration validity.

Before density values were read, chronological membership was fixed from
archive event names:8 O1/O2 events and35 O3 events. Exact names are retained
in `data/derived/gw-mdr-v1/density_audit.json`. Both groups were analyzed in the
publication; this is not an independent external holdout. No event was selected
because of a residual and no deviation quantiles were computed.

## Reproduction and next action

`scripts/gw_mdr_fetch.py` implements the bounded acquisition.
`scripts/gw_mdr_density_audit.py --check` rehashes the archive, verifies ZIP
member CRCs on read, repeats the grid checks and matches the artifact exactly.
No sampler, author code, installation, raw strain fit or full test suite run.

Next: certify which grids implement flat physicalA0 versus effective-amplitude
priors and the relationship to the separate mass-prior product. Recover the
published alpha0 combined reference before any chronological comparison.
Then use log-density products with explicit prior factors and support checks;
do not multiply unmatched effective-parameter posteriors or interpret a flat
A0 prior as a flat m_g prior. If input conventions cannot be certified, stop
combination and record the missing information. No broader exponent scan.

Added94,852,526 retained source bytes; cumulative3,838,025,885. One serial
download completed; no jobs running. Standing ultimate goal remains open.
