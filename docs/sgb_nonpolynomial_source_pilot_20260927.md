# Non-Polynomial Known-Answer Source Pilot

## Why This Batch

The preceding corrected-projection batch made concrete progress by disproving
use of that particular coefficient projection as an error-floor proxy. It did
not identify the best representation or solve error. This batch broadens the
known-answer test rather than performing more resolution sweeps on the old
low-degree polynomial target. Neither target is an astrophysical observation.

Protocol frozen before source evaluation:
`docs/sgb_nonpolynomial_target_protocol.json`.

## Target

Use existing exact binary64 spin a=0.85 and radial scale p, with x=p/r:

```text
Delta = r^2 - 2r + a^2
D = 1 + 25(x - 1/2)^2
q = (Delta/r^2)^3 / D
H1 = x^2 q P2(u)
H2 = 2x q P4(u)
H3 = -H1
H4 = H3 + x^2 (1-u^2) q P4(u)
```

Here P2 and P4 are the Legendre polynomials. For real x, D>=1. The field is
smooth on the real exterior and not a finite radial polynomial. A symbolic
cancellation check at u=1/3 retains a nonconstant radial denominator.

All12 checks of H1..H4 and their first two radial derivatives show a numerator
divisible by Delta and a denominator coprime with Delta. They therefore vanish
at the true outer horizon, not merely the rounded production radius. Axis
equality H4=H3 at u=+/-1 also holds. Symbolic x->0 limits of H1/x^2,H2/x,H3/x^2,
H4/x^2 are finite and retained in the report. Charge is zero. This does NOT
test nonzero horizon boundary data or charge modes.

## Independent Source Construction

At preselected existing training indices0,864,1727,1989,2204,2312:

1. Differentiate the metric perturbation symbolically with SymPy and evaluate
   at exact rational versions of the production coordinates.
2. Apply the existing exact rational tangent-Ricci implementation to those
   direct metric derivatives.
3. Separately differentiate closed-form scalar fields with mpmath; use explicit
   numeric P2/P4 formulas, not a spectral parameter vector or symbolic derivative
   expressions. Pass those24 jets through the production jet-to-metric map
   and complex-step Ricci implementation at100/120 digits.
4. Compare112 mapped metric entries/derivatives and eight source components.

No source is constructed as a design matrix times selected coefficients.
The paths still share geometry and index conventions, so this is an independent
arithmetic/construction control, not external physics validation.

## Results

- All six points pass; each has a nonzero exact source component.
- All eight source components agree at60 serialized digits across both
  precisions and the exact rational calculation.
- Largest normalized metric-derivative difference:7.883e-99 (rounded upward).
- Largest normalized source difference:1.288e-102 (rounded upward).
- Normalization is abs(actual-exact)/(1+abs(exact)), NOT pure relative error
  for tiny sources. Both gates were fixed at1e-70 before evaluation.
- Source-pilot build and complete reconstruction replay both exit0 and match
  the full report exactly. All symbolic boundary checks pass again on replay.

Only six worker processes are useful for six pilot tasks. Full-grid work can
use32 independent workers. No new fit or resolution-convergence result exists.
The24 reserved probes remain untouched.

## Artifacts

Target implementation: `scripts/sgb_nonpolynomial_target.py`.
Source pilot: `scripts/sgb_nonpolynomial_source_pilot.py`.
Report: `data/derived/sgb-nonpolynomial-source-pilot-v1/report.json`.
SHA256:
`63d64bd0b3d2d3517e1d69d76f548c06e5a8b372044f26c1041cc77428730cdb`.
Report retains exact rational sources, both precision results, coordinates,
boundary proofs and source/input hashes. Old polynomial artifacts are unchanged.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_nonpolynomial_source_pilot.py --verify
```

## Next Batch

Build and replay the full2313-point source cache using this frozen direct
construction; enforce exact agreement with all six pilot records. Before
fitting, freeze a separate comparison protocol: retained raw/corrected designs
at all three existing resolutions, fixed weights/cutoff, all repetitions and
outcomes, and diagnostics against this analytic target rather than the old
polynomial target. Check that preserved weights are appropriate for interpreting
the new source and report component scales without retuning after outcomes.
Do not claim that passing this six-point source pilot qualifies the solver.

No observational discovery, physical-source solution, new physics or
GR/quantum bridge has been established.
