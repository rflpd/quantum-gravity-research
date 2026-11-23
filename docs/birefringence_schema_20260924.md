# Birefringence schema and physical scope

Date: 2026-09-24. Previous turn: progress, verified acquisition.
This batch: schema inspection and source-method qualification, not inference.

## Verified local facts

`scripts/birefringence_schema.py` checks the archive hash, parses only literal
event lists with Python AST (no author-code execution), and opens the HDF in
memory. It reads metadata, not sample values. Two runs agree exactly.
The script emits SyntaxWarnings from invalid escapes in upstream plotting
strings during AST parsing; parsing succeeds. Upstream files remain untouched.

HDF SHA256:
`68caf5072b4cd53c5478177e356d203874eb393988feb17691ce728e6a1901d2`.
Forty compound datasets, one per event, match the forty selected O4a names.
The plotting source lists 41 candidates and excludes GW231123_135430 before
reading; the HDF already contains only the forty selected events. Despite its
GWTC-4.0 filename and broad README description, it is not an older-plus-newer
catalog for a disjoint observing-period comparison.

Fields: ra, dec, ssb_coeff, luminosity_distance, logL, weights, kv5_eff (float64).
Dataset attributes name duration and tukey_roll_off; no root attributes.
No stored joint likelihood function or prior object is identified by this
schema. A logL value at each draw is not a callable marginalized likelihood.
Artifact: `data/derived/gw-birefringence-v1/schema.json`.

## Paper cross-check

[P2500066-v9, Sec. 3.2, Eqs. 14-17](https://dcc.ligo.org/public/0198/P2500066/009/paperII.pdf)
describes frequency-squared polarization rotation with beta proportional to
the magnitude of an effective coefficient times a cosmological propagation
time. The effective coefficient is a spherical-harmonic combination of sixteen
real degrees of freedom, with coefficient units of metres. The prior is flat
in effective coefficient times propagation time, not automatically flat in
each harmonic coefficient. The paper's combination uses forty O4a events,
omits GW231123, and notes a prior-driven shift for GW231028. These are reported
method statements, not independently validated likelihood or correction claims.
PDF text inspected; no visual equation verification claimed. The PDF displays
a July 2026 draft date; it must not be conflated with the March release date.

## Consequences for our question

The supplied combination source explicitly assigns random signs and reports
absolute harmonic coefficients. We therefore cannot interpret its generated
signed sample mean as a measured preferred handedness. The printed effective
magnitude model also makes a global coefficient reversal observationally
indistinguishable within that prescription. This does not prove that a fuller
waveform with retained orientation information cannot determine a sign.

Magnitude and anisotropy constraints remain possible in principle. For a
candidate joint analysis the event likelihood must be evaluated at the
sky-dependent effective coefficient under a common coefficient vector, with
the original sampling prior divided out and a new common prior specified.
Randomly signing independent event draws followed by least-squares inversion
does not, without further justification, supply that likelihood construction.
No accusation of an author-code bug is made here.

## Next bounded batch

Before any fit, qualify the retained data numerically: finite values, angle
ranges, positive total weights and effective sample sizes, coefficient support,
and the relationship of ssb_coeff, kv5_eff and distance. Freeze tests before
reading values; report conditioning and correction limitations rather than
anomalies. Locate exact prior support and parameter-transform convention from
the paper's referenced implementation/configuration, not guessed column units.
If insufficient, stop common-coefficient inference; do not fabricate a flat
prior or interpret low ESS as a physics signal. No full SVD production run.

No source download this batch; source ledger remains 4,347,808,101 bytes.
No posterior statistic, limit, empirical anomaly or independent discovery.
No jobs remain from this batch; overall objective remains active.
