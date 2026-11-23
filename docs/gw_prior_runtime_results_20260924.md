# Actual Bilby prior evaluation verified

Standing-goal batch complete; prior evaluation advanced from a source-guided
reconstruction to execution of installed Bilby2.6.0. No new physics, sampler,
selection validation or published population-baseline reproduction.

## Result

The actual `UniformSourceFrame` density matches the previously saved reconstructed
table with maximum relative difference0.0 at every one of11,908posterior distances
and10,001deterministic distance-grid points. Actual paired chirp-mass/mass-ratio
densities agree with independent analytic normalization to4.45e-16 relative error.
Density is zero outside support; normalization passes1e-12 tolerance.
Installed gw/prior.py, gw/cosmology.py and core/prior/interpolated.py match the
previously inspected version-tag source SHA256 values exactly.

Seven verification groups plus exact replay pass. This validates these prior
classes with recorded parameters in THIS runtime, not the whole PE pipeline.
Earlier continuous-versus-tabulated discrepancy remains real; no threshold was
relaxed and the historical coordinate-assumption failure remains preserved.

## Environment and resources

Created `.venv-prior-runtime`, an overlay that installs pinned wheels locally and
uses `.venv` as read-only package fallback through research_base.pth. No main
environment files were modified by installation. Confirmed main NumPy remains
2.5.3 and main environment still has no Bilby. Overlay imports Bilby2.6.0,
NumPy2.2.6, inherited SciPy1.18.1, Astropy8.0.1 and h5py3.16.0. NumPy2.2.6
supports the original np.trapz call without monkeypatching the prior source.
Offline pip check reports no broken requirements. No LAL waveform or sampler ran.

Eleven pinned wheel packages plus PyPI metadata were downloaded sequentially,
with wheel sizes and publisher SHA256 checked before offline no-deps installation.
Total **34,079,924bytes**, under64MiB cap; conservatively included dependency
payload in scientific acquisition accounting: cumulative **2,448,679,495bytes**.
The100GiB free reserve was maintained. No source builds, outreach, paid work,
event acquisition, deletion or background jobs.

This is not a fully hermetic copy of the authors' production environment. It
inherits local packages; changes to the base could alter future behavior.
Effective imported versions and paths are recorded in `effective_environment.json`.
Use THAT record for runtime provenance: the original result's runtime_versions
dictionary enumerates visible distributions and can include a shadowed base
version (notably NumPy). This bookkeeping limitation does not affect assertions
on actually imported NumPy2.2.6/Bilby2.6.0 or the numerical comparisons. Both
records retained, no silent alteration of the original result.

## Reproduction

Scope: `docs/gw_prior_runtime_scope_20260924.md`.
Receipts/wheels: `data/raw/gw-prior-runtime-v1/`.
Results: `data/derived/gw-prior-runtime-v1/result.json` and effective environment.
Dependency fetch pins: `scripts/gw_prior_runtime_fetch.py`.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv-prior-runtime/bin/python scripts/gw_prior_runtime_verify.py --verify
.venv/bin/python -m pip --python .venv-prior-runtime/bin/python check
```

No serialized HDF prior strings were evaluated. Explicit reviewed constructors
were used. Prior class identity and wheel receipts are hash-checked during replay.
Replay refuses any interpreter outside the overlay or unexpected Bilby/NumPy.

## Next scientific gate

Stop auditing this distance grid. The next batch should validate the selection
adapter: exact injection identity, coordinate/draw-density transformations,
run-specific detection rules including semianalytic O1/O2, generated count and
observing-time normalization. Establish these before any population or propagation
fit. Calibration nuisance sampling and production population configuration remain
open too; this prior result alone does not authorize a discovery claim or the
89GB catalog transfer. Goal remains active; heavy-curvature work stays closed
at its documented conditional result rather than being repeated.
