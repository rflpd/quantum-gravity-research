# Analysis products acquired and mapped

2026-09-24. Previous batch was progress on source qualification. This batch
acquires the actual published run products and identifies a concrete replay
path. No author software was executed, no observations fitted, no discovery.

## Acquisition and integrity

Pinned source: https://zenodo.org/records/13899771 . Analysis.tar.bz2 is
247,273,012bytes. One serial download completed in116.870seconds. Publisher
MD5 matches872aa3d26b06cd0d3e34cb5f954fa75b; local SHA256 is
4739767d646d2e8f6d424241a467e35769b949ab1ae44a267b91ed857f24edb7.
Receipts: data/derived/pulsar-sep-analysis-v1/acquisition.json and inventory.json.
Total added scientific-source bytes in this batch247,273,012; all three
pulsar batches together248,019,306bytes. Derived text copies are not counted
as new acquired sources.

Inventory has97 members with351,784,027 total expanded bytes. Only112,645
bytes of selected text were retained under numeric .txt names; no arbitrary
archive paths were extracted. No .npz arrays, object payloads, notebooks or
author scripts were executed. No running download remains. The100GiB disk
reserve held throughout this bounded acquisition.

## Actual products located

Archive prefix Analysis/Synthesis/ contains:

- PL3GR and planetGR mean/max and refitted parameter files and residual NPZs.
- MCMC-PL3SEP.npz and MCMC-planetSEP.npz, as well as GR model samples.
- PlanetSEP mean/max parameter files. No separately named PL3SEP parfile
  appears in the complete member inventory; do not infer its absence from
  inside the NPZ, whose schema has not yet been inspected.
- Minimal Tempo2 file0337+1715.par-nofit-DE430.

The readmes and collect.py distinguish posterior-derived starts from later
deterministic refits. collect.py points to historical run directories not
included as such in this archive; it is not a working acquisition script for
the released layout. All model-specific prior settings and original command
lines are not thereby established.

Actual PL3GR-max-bestfit and planetGR-max-bestfit parameter files use
integrator3, parameter_set6, interpsteps250 and integration_tolerance about
1e-16. These are released settings, not independent accuracy guarantees.
PL3 uses specialcase RN_PL; the planet file includes explicit extra-body
parameters. The two GR files fix SEP_D=0. PlanetSEP files activate SEP_D.
Parameter value/scale/fit-flag columns must not be confused with posterior
mean/standard-error columns.

The minimal Tempo2 file explicitly selects EPHEM DE430, CLK TT(BIPM2019),
UNITS TCB, TIMEEPH IF99 and T2CMETHOD IAU2000B. This identifies requested
conventions, not the exact runtime file versions actually used. Clock,
observatory and ephemeris binaries remain to be sourced and pinned before
any timing-model replay; no silent replacement by current defaults.

The local copied parameter files are mapped to archive member names in
inventory.json. In particular text/00028.txt is PL3GR-max-bestfit,
text/00096.txt is planetGR-max-bestfit, and text/00067.txt is planetSEP-max.

## Reproducibility gap and feasible next check

Analysis/statistics.py reads res, errs and npar from saved residual NPZs
and passes them to outils.fitstatistics. The bundled nutimo/src/outils.py
does not contain that symbol or definition (text search and AST check).
The analysis readme directs users to that bundled helper. Thus the released
helper does not supply the named API on this inspected path. A different
unreleased helper may have been used; this is not evidence that the paper's
numbers or gravity inference are wrong. Do not run the script blindly,
install a coincidentally named package, or invent an author implementation.

Next bounded step: offline, inspect NPZ headers with a structured reader and
reject object dtypes; use allow_pickle=False for any numerical loading.
Select only PL2GR-mean (for the earlier denominator check), PL3GR-max-bestfit
and planetGR-max-bestfit reference residual products. Independently calculate
N, sum((res/errs)^2), degrees of freedom and explicitly defined AIC/BIC
conventions. Verify uncertainty units, EFAC treatment, mean-offset treatment,
and npar semantics against source/table before interpreting differences.
No posterior fit, baseline ODE integration or raw timing substitution.

This can test whether released reference products reproduce the table and
clarify the footnote mismatch before an expensive runtime build. It is a
reproduction gate, not a novelty claim or independent observation. Header or
schema mismatch must be reported, not bypassed with pickle execution. Bound
the next check to60CPU-seconds and10MiB derived output, no network acquisition.
Keep the broad discovery goal intact: a successful table replay still leaves
physical identifiability, runtime validation and a nonduplicative test open.

## Verification

Frozen acquisition script: scripts/pulsar_sep_analysis_fetch.py and contract
pulsar_sep_analysis_scope_20260924.md. Acquisition/session43182 terminal0;
subsequent tar text inspections also terminal0. Offline tests:

```bash
.venv/bin/python -m unittest tests.test_pulsar_sep_analysis tests.test_pulsar_sep_model tests.test_pulsar_sep_inventory
```

Checks cover archive checksum/size/hash replay; selected-text integrity and
selection policy; absent bundled helper; prior model/data tests. These tests
do not validate dynamics or statistical claims. No installation, fitting,
external contact, deletion, paid work or full research-suite rerun.
All12 tests passed in3.395s. Static AST parsing of the author's helper emitted
an invalid-escape SyntaxWarning; parsing succeeded and no author code ran.
