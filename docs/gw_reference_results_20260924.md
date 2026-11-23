# Published reference result recovered

## Provenance

Downloaded only `icarogw_fullpop_spectral.json`, Zenodo20378418,37,371,566bytes.
Publisher MD5 verified: `19a8f54c381eff035b90def3bd56001f`.
SHA256: `eaf3188fdbd4fda1f1713774977eb8475128236e1e98b2006dde9ad0b3eea89e`.
Original and receipt in `data/raw/gw-reference-v1/`; audit in
`data/derived/gw-reference-v1/audit.json`. Scope in `gw_reference_scope_20260924.md`.
Acquisition15.82seconds, no retry. Cumulative retained-source bytes3,628,230,837.
Disk before transfer129,733,689,344bytes, sufficient for100GiB floor after payload.

## Recovered production facts

Plain JSON parsing recovered7,247 posterior rows and26 columns, including23
sampled parameters, fixed Om0 and log likelihood/prior. Every posterior value
is finite, each sampled parameter lies inside its stored prior bounds, and
all Om0 values equal the stored DeltaFunction0.3065. These are schema/support
checks, not convergence or likelihood verification.

Full stored priors, parameter order, sampler kwargs and environment metadata
are copied as plain data into the audit artifact. Prior dictionary has23
Uniform/LogUniform sampled priors, one fixed prior and one constraint, plus
serialization tags. H0 is Uniform(10,200). The `peak_constraint` is bounded
0..5000, but its conversion function is NOT provided or verified here.
Do not guess it from the variable name.

Stored sampler: Nessai; nlive1000, stopping0.1, n_pool16, pytorch_threads1;
seed is null, not a recovered reproducible seed. Stored versions include
icarogw2.0.3, Bilby2.6.0, Nessai0.15.2, NumPy2.3.5, SciPy1.17.1 and Astropy7.2.0.
Version labels are not production commit hashes. Environment entries mentioning
CUDA packages do not prove GPU utilization. Sampler `exit_code=130` is a stored
kwarg, NOT evidence that this run exited with that status.

Stored sampling_time835978.032442seconds and1,730,223 likelihood evaluations
are reference metadata, not a benchmark measured on this computer.

As a checksum-independent semantic check, equal-weight reference H0 quantiles
at5/50/95% are49.8780/71.5675/98.1870 km/s/Mpc. These summarize someone else's
posterior, not our independent measurement, model comparison or reproduction.

## What is still absent

`meta_data.likelihood` is explicitly null. The file does not supply a usable
likelihood object/configuration, injection path/hash, detection cuts, numerical
validity thresholds, constraint conversion implementation, or exact production
commit. Full rate/model semantics and per-event handling remain unresolved.
Do not execute embedded module tags or attempt to unpickle sampler resume files.
Raw NaN evidence-related placeholders remain unchanged; the derived artifact
is strict finite JSON and does not reinterpret those values.

Thus priors and sampler settings are substantially recovered, but an executable
baseline contract is not. No full catalog inference, uncertainty claim, or
new-physics result is justified yet.

## Verification and next gate

`scripts/gw_reference_audit.py` rehashes source, checks table consistency,
finiteness, all23 prior supports and the fixed value. Exact audit replay passes.
No Bilby objects or third-party code instantiated.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/gw_reference_audit.py
```

Next bounded public-source check should target the actual FullPop production
script/config and peak_constraint conversion, using the newly recovered
parameter names and icarogw2.0.3 rather than guessed current defaults. If those
are not publicly recoverable, retire exact full-catalog replication as the
immediate route and choose an explicitly independent, smaller scientific test
with demonstrable sensitivity to a defined physical deviation. Do not resume
toy selection-variance loops or download all235 containers to compensate for
missing configuration. No sampler or batch process remains running.

The heavy-curvature prerequisite remains addressed in its earlier report;
the full research goal remains open, with no discovery claimed.
