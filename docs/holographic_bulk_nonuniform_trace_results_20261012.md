# Actual physical nonuniform quantum response and UV audit

Previous goal turn PROGRESS: physical nonuniform DN operator established.
This turn evaluates its actual cap-source quantum trace, with both heat
legs, then independently derives/checks missing geometric UV subtractions.
Full objective remains ACTIVE; this is not the complete entropy correction.

## Reproducible evidence

[Derivation and exact plane formulas](holographic_bulk_nonuniform_trace_argument_20261012.md).
[Main protocol](holographic_bulk_nonuniform_trace_protocol_20261012.md),
[script](../scripts/holographic_bulk_nonuniform_trace.py),
[report](../data/derived/holographic-bulk-nonuniform-trace-v1/report.json):
six gates and full fresh replay pass, exit0.

[UV protocol](holographic_bulk_nonuniform_uv_protocol_20261012.md),
[script](../scripts/holographic_bulk_nonuniform_uv.py),
[report](../data/derived/holographic-bulk-nonuniform-uv-v1/report.json):
five gates and full fresh replay pass, exit0. Six new focused tests pass.
All22 immediate provenance entries match. Full project suite not rerun;
previous unrelated failures remain retained.

SHA256:

```
main: 2b14d44369f2b382c9af59123e1f3434533d2de41d7709dd43a465715744119f
UV: 54b6fb03bcdb14ed441affcec976758ad6436c3405c33c6c4331fc3a544bd982
```

Initial main execution completed arithmetic but failed JSON serialization
of numpy.bool_ before writing any report. Explicit bool conversion fixed
that software failure before first report creation; thresholds were not
changed. It is not an additional passing scientific run.

## Actual source result

Wall=.04, omega=cos(x), p=1, actual reflected-source Fourier weight
Jomega=.0520969102907746. Components below are deltaF BEFORE sqrt(2)*pi:

| ell | Both heat legs | DN scalar weight | DN shape |
| --- | --- | --- | --- |
| .16 | 2.69331700353 | -.894435812890 | -.00162728734640 |
| .08 | 21.5332800442 | -7.17021406850 | -.00648875557037 |
| .04 | 172.233352924 | -57.3958117422 | -.0259254601316 |

Largest componentwise source/position/transverse/domain refinements are
5.373e-10,3.142e-9,1.222e-14,2.567e-5 respectively. Near-roundoff transverse
agreement is not a certified quadrature bound. The p0 uniform check agrees
at roundoff. Independent real-space DN comparison on a different finite
box has relative differences2.289e-5 (weight),1.102e-3 (shape), within the
declared1e-2 control. It does not validate the heat variation independently.

## Required subtractions, not fitted coefficients

For the unrestricted plane the response per Jomega has divergences

```
1/(4*sqrt(pi)*ell^3)
-zeta*p^2/(16*pi*ell^2)
+p^2/(32*sqrt(pi)*ell)
-zeta*p^4*log(1/(mu*ell))/(128*pi).
```

The previous uniform identity subtraction removes only the first term.
The others correspond along this graph family to local intrinsic/extrinsic
geometry and a derivative-curvature logarithm. Their coefficients come
from exact integrals and asymptotic expansions, not a fit to source data.
The logarithm arises from the p^4/(64*|u|^2) angular-average term in the
shape integrand. It is not a new-physics anomaly claim.

The UV report compares independent radial/heat-time Bessel integrals and
an exact elliptic-coordinate Bessel shape formula with production Cartesian
momentum quadrature for p=.5,1,2 and ell=.16,.08,.04,.02. Maximum relative
cross-method errors:4.00e-15 heat,8.89e-15 conformal,2.00e-13 shape.
Radial refinement maximum4.45e-15; Cartesian refinement1.534e-12.
Agreement verifies these integrals, not every physical renormalization term.

After subtraction, the plane finite limit per Jomega is
-zeta*p^4/(256*pi)*(log(16*mu^2/p^2)-EulerGamma-3). Its p^4*log|p| part
is nonlocal; its local p^4 constant depends on the stated scale convention.
The expected change under mu->2*mu is verified without tuning coefficients.

At mu=1 the ACTUAL finite-cutoff source values after all displayed
subtractions, including the sqrt(2)*pi factor, are:

| ell | Subtracted response | Absolute y-domain change |
| --- | --- | --- |
| .16 | -.00371341528831 | 2.44731e-6 |
| .08 | -.00105177093692 | 2.52952e-6 |
| .04 | -.0000268714955676 | 2.54728e-6 |

The full-plane, cap-removal predicted limit in this convention is
9.26278453549e-6. The finite samples are not asserted to have reached it.
Cap effects, finite-ell terms and periodic IR corrections remain. The
finest residual has roughly ten-percent observed box sensitivity, despite
excellent raw component accuracy. Do not present it as a precision final
renormalized response or infer the limit from these three points.

## Independent review and limits

Hegel (01a13099-f5d2-7aa3-9f86-452775ac3736) independently derived the UV
coefficients, identified the logarithm, supplied the exact elliptic and
heat-time representations, and reviewed both implementations read-only.
No blocking normalization/sign error for the frozen parameter range.
Reviewer did not rerun numerical production/tests/replay. All batch jobs
exited and reviewer closed. Internal review is not external peer review.

Known unused edge case: `finite_limit(0)` in the frozen UV helper divides
by zero, although its continuous limit is zero. Production uses strictly
positive p. Do not call that helper at zero without a separately versioned
guard. Existing profile FFT helpers require even grids, as used here.

The local functional in the argument is a representative subtraction only
along this linearized graph branch. Intrinsic and extrinsic invariants are
not independently distinguishable here; a nonlinear completion and a
well-posed complete gravitational variational principle are not proved.
Radial-contact shape transport remains unresolved. No full contact-inclusive
boundary tensor, backreacted metric, modular graviton/QES term, interacting
state map or entropy-ledger entry is completed by this calculation.

## Next physical task

Derive normal-smearing/contact transport on the actual deformed AdS graph,
using the same reference O_zeta, induced half-density measure, source and
heat regulator. Specify the radial coordinate and order of limits; a
constant-contact subtraction from a fixed flat wall cannot simply be
copied to a displaced surface. Determine which local terms are already
included in the DN finite-part convention and prevent double counting
with the newly derived geometric subtractions.

Then formulate the finite-cutoff Ward/shape response in that common
prescription and match the physical Einstein constraints. More raw trace
grids alone do not resolve this contact/state question. Only after that
identification return to the actual modular graviton integral and vertical
QES surface term, keeping matter, state/reference, counterterm and gravity
entropy terms distinct until the complete unfitted replica comparison.
