# Corrected PTA Spectral Product Acquisition

## Outcome

Previous turn closed S0-2 after failed exact-data access. This batch moved to
a locally untested release and successfully acquired numerical products before
building a physics fit. No fitted parameters, significance or new signal yet.
The heavy-field prerequisite and all prior branch closures remain unchanged.

## Version Gate

[NANOGrav release 21844115](https://zenodo.org/records/21844115), version2.0.0,
dated August7,2026, corrects free-spectrum posteriors affected by a parallel
tempering sampler bug. Its change log names exceptions to rerunning older
configurations. The downloaded archive contains three configurations: CURN,
HD-correlated, and the HD component of a joint HD/monopole/dipole/CURN analysis.
The latter is NOT the similarly named no-CURN exception in the change log.
All three embedded logs refer to `ptswapfix` source cores.

These are posterior KDE products, not raw timing measurements. They are
alternative analyses of shared observations, not independent experiments.
The reported correction is the collaboration's result, not our discovery.

## Local Verification

`scripts/pta_kde_source_gate.py` downloaded 2,975,291 bytes and matched the
repository MD5 b18bfd6fcfa310b7b9f9f0b4293eaefe. SHA256:
9784c9d047f437a138bb8ede41b6a93aa87d530e9557f7225617df4cb82068a5.
Archive, receipt and array inventory: `data/raw/pta-kde-source-v1/`.
No archive code was extracted or executed; NumPy loading disabled pickle.

`scripts/pta_kde_integrity.py` rechecks the source hash, dimensions, finite
values, ordered grids and harmonic spacing. All three arrays have shape
(1,30,10000), with 300,000 finite log-density entries each. The grid in
log10(rho) spans -9 to -4. Integrating exp(log_density) over that grid gives
maximum departures from unit mass of 2.4804e-5 (CURN), 2.1847e-5 (HD), and
6.1209e-6 (joint-analysis HD component). These are numerical integrity checks,
not validation of KDE approximation accuracy or posterior sampling convergence.
Output: `data/derived/pta-kde-integrity-v1/checks.json`.

The HD/CURN first frequency is 1.976826457568005e-9 Hz, whereas the joint
analysis uses 1.9756206614927734e-9 Hz. Do not assume equal frequency coordinates.
The HD ZIP directory has a literal trailing space before its slash; preserve
exact member names when reading. The archive has no README despite the record's
generic file description; metadata logs are present.

## Inference Contract Before Fitting

The [refitting method paper](https://doi.org/10.1103/PhysRevD.108.103019)
describes fast inference using intermediate spectral posterior products. Its
abstract was inspected; full approximation assumptions remain to be checked.
A density integrates to one without necessarily being an exact likelihood.

Next retain the full method source and inspect the official Ceffyl evaluator:
establish density log convention, reference prior, rho-to-spectrum conversion,
cross-frequency factorisation assumptions, interpolation and prior boundaries.
Use one fixed HD configuration first; no multiplication of the three products.
Then replay a published power-law baseline appropriate to the corrected release,
not a superseded central value. Define the comparison tolerance before fitting.

Do not announce spectral deviations from marginal KDE peaks, infer alternative
polarizations from a spectrum conditioned on HD correlations, or call a preferred
spectral shape uniquely quantum gravitational. Astrophysical population and noise
alternatives must remain explicit. Another PTA can only provide independent
validation after overlap and shared-systematic handling; no such validation
dataset has been qualified yet. Acquisition succeeds, discovery qualification
does not. Overall objective stays active and unachieved.
