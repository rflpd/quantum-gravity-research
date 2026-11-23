# Prior and coordinate audit

Standing-goal continuation; interrupted preceding research turn classified as
progress: source audit exposed a testable coordinate inconsistency. On resume,
no matching active Python process remained. Saved results were inspected rather
than acquisitions restarted. No physics discovery or population likelihood run.

## Verified continuous prior

Recorded Bilby2.6.0 source files were retained from version tag `v2.6.0` with
retrieval URLs and SHA256. They were read, not imported. Prior-string constants
were extracted with AST literal parsing, not evaluated as code. Tag contents are
hash-pinned locally, not represented as a separately verified production commit.

For detector-frame chirp mass M and mass ratio q, the recorded paired priors have
p(M) proportional to M and p(q) proportional to (1+q)^(2/5)/q^(6/5).
The component-mass transformation is

```text
m1 = M (1+q)^(1/5) q^(-3/5)
m2 = q m1
|d(m1,m2)/d(M,q)| = M (1+q)^(2/5) q^(-6/5).
```

The Jacobian agrees with finite differences. Quadrature and the source's
hypergeometric primitive give the q integral4.506712558554875. Density in
(m1,m2) is therefore constant over the transformed M/q rectangle, not an arbitrary
rectangular component-mass support. Its area is4624.559162206854 in squared
solar-mass units. Component extrema over this support are m1=[22.4303,300.5935],
m2=[5.9491,56.6669]; the additional1-1000 constraints are inactive for THIS event.
Monotonic component transformations put these extrema at rectangle corners.
All11,908 posterior rows satisfy recorded mass/distance support; reconstructed
detector-frame masses match within2.85e-14solar masses.

The continuous distance prior is

```text
p(z) = [dVc/dz / (1+z)] / N
p(dL) = p(z) / (ddL/dz)
```

with dL in[10,10000]Mpc. Bilby's Planck15_LAL definition is flat LambdaCDM,
H0=67.9,Omega_m=0.3065,Tcmb0=0. Independent quadrature agrees with Astropy
distances to3.16e-14 relative error on51 points; integration in dL normalizes to
1.000000000000002. Normalized p(dL)/p_Euclidean(dL) at1000Mpc is10.3594 and at
10000Mpc0.42335. These are normalized prior-density ratios, NOT evidence ratios.
Bilby's implementation uses a1000-point grid and numerical gradient/interpolation;
its complete numerical implementation has NOT been replayed or error-bounded.
This audit establishes the continuous law, not bitwise agreement with production.

Source references: locally retained `data/raw/gw-prior-v1/gw_prior.py`,
`cosmology.py`, `analytical.py` and `receipts.json`; upstream
[Bilby v2.6.0 prior source](https://github.com/bilby-dev/bilby/blob/v2.6.0/bilby/gw/prior.py)
and [cosmology source](https://github.com/bilby-dev/bilby/blob/v2.6.0/bilby/gw/cosmology.py).

## Failed assumption, retained

The original sample-distance test required agreement with prior-cosmology
redshifts at1e-4 relative tolerance. It FAILED: maximum discrepancy0.00225951,
or0.22595%. The threshold and original result were not altered.
Three other original audit tests passed. The original test command intentionally
continues to return failure until its assumption is reviewed, not silently relaxed.

A separate comparison found the stored redshifts reproduce luminosity distances
using standard Astropy Planck15 to1.16725e-8 relative error; Planck18 does not
match as closely. Stored source masses equal detector masses/(1+stored z).
This supports a derived-coordinate convention difference. It does not identify
the exact postprocessing code, establish a collaboration-analysis bug, or expose
new physics. Prior cosmology and derived display coordinates need not be the same.

## Correction checked without changing originals

Recomputed all11,908 redshifts from stored luminosity distances using the continuous
Planck15_LAL distance law and independent root solves. Astropy independently
reconstructs distances within3.94e-14 relative error. Detector/source mass
roundtrips and serialized coordinate equality also pass. Derived arrays live in
`data/derived/gw-prior-v1/prior_cosmology_coordinates.npz`, explicitly labeled
prior-cosmology coordinates; originals remain unchanged.

Compared with stored derived coordinates, recomputed redshifts differ by
0.00011256 to0.00070881. The largest primary source-mass fractional change is
0.04163%. This is a model-convention difference, not an observed mass change.
For a future inference, recompute coordinates under EACH candidate cosmology
and propagation law. Do not fix these new diagnostic redshifts as observational
inputs; the mass/distance prior must be evaluated in its original coordinates
with the correct transformation. Do not divide by total stored log_prior as a
substitute for the required marginal prior. Selection and population calibration
remain essential; this event alone cannot determine propagation.

## Verification and next gate

Artifacts: `data/derived/gw-prior-v1/result.json`, `coordinate_diagnostic.json`,
`prior_cosmology_roundtrip.json`; code/input hashes are included.

```bash
# Historical gate: 3 pass, 1 fails on the now-diagnosed coordinate assumption.
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_prior_audit.py --test
# Diagnostic: 3 pass, including independent confirmation of the discrepancy.
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_prior_coordinate_diagnostic.py --test
```

`gw_prior_roundtrip.py` executed5 recorded assertions on all rows and serialized
results. It refuses to overwrite existing artifacts. No full inference readiness
claim: interpolation fidelity, production prior handling, calibration, selection
adapter and full235-event acquisition are unresolved. Next bounded gate should
validate the actual numerical PE-prior evaluation against the pinned definition,
including the distinction between nuisance sampling and marginalization; not fit
a propagation parameter to this one event or repeat target selection.

New source payload121,304bytes in the pre-interruption source audit; no additional
acquisition on resume. Cumulative **2,414,592,537bytes**. No dependencies installed,
remote code run, original artifacts changed, paid work, deletion or background job.
Goal active. Heavy-curvature-first work remains documented2026-09-18, not reopened.
