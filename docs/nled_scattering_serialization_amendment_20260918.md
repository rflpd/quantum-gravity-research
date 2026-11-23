# Scattering output-serialization repair

The first calculation attempt reached json.dumps(report) and failed because
an angular-control checks_pass was numpy.bool rather than Python bool.
No scientific JSON ledger was written, so no numerical success or failure
is claimed from that attempt. Its traceback is retained:
`data/verification/discovery_nled_scattering_run_20260918.log`,
SHA2562adedf5daa11669964c2be0101bf13482232944042f5b92bfc4737013dcde611.
Exact code is archived at
`data/derived/nled-scattering-v1/failed_serialization_ab069b38.py`,
SHA256ab069b38d8bc269036aca2e5dbfcd6611fd5b15dd10742113f3877a474001dff.

Repair only the output boolean conversion and add a JSON serialization
regression test. Numerical equations, grids, tolerances, source data,
resources and acceptance criteria are unchanged. Freeze this note in the
new script and ledger. Reexecute one primary and one independent replay
under the original1200s/10MB ceilings. The preliminary11 tests passed in
0.366s but did not cover serialization, demonstrating that coverage gap.
No new acquisition or scope extension; the broad goal remains ACTIVE.
