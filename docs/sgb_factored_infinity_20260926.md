# Boundary-Factored Coordinates

The preceding causal control reduced some distant residuals but worsened
others. A post-fit correction is not a solution. This batch constructs a
candidate representation for enforcing infinity and axis conditions inside
the next solve. No fit has yet been performed in these coordinates.

## Representation

With compact coordinate x=p/r and even angular coordinate dependence:

```
H1 = -c*x/p + x^2*A(x,u)
H2 = -c/2 + x*B(x,u)
H3 = c*(1-x/p) + x^2*C(x,u)
H4 = H3 + x^2*(1-u^2)*E(x,u)
```

c is a free constant, not fixed to zero. A and C have radial degree n-2
and angular degree L. B has radial degree n-1 and angular degree L.
E has radial degree n-2 and angular degree L-2. Blocks use shifted
Chebyshev radial and even Legendre angular polynomials.

All seven leading infinity conditions and H3=H4 at both axes hold
algebraically. H2's infinity slope remains free. Evaluation keeps the
factors intact; expanding the final answer into legacy binary64 coefficients
and evaluating by cancellation would forfeit that numerical advantage.

The form follows polynomial divisibility: zero value and slope imply a
factor x^2; a zero value alone implies x; the even difference H4-H3,
vanishing at u=+/-1, contains 1-u^2. Thus these factors are not intended
as additional physical constraints. Horizon conditions are NOT automatic.

## Checks Completed

- Symbolic seven infinity identities and both axis identities pass.
- Independent explicit SymPy polynomials and differentiated r,u jets agree
  with the recurrence/product-rule implementation to maximum 5.793e-89
  at 90 decimal digits, for three prescribed exterior points.
- Exact rational small-system test n=4,L=4: 60 ambient coefficients,
  constraint rank 23, factored-map rank 37. The constraint matrix times
  the map vanishes exactly. Its 37 columns span the full allowed subspace.
- For L=30 the parameter counts before horizon constraints are
  1340/1592/1844 for n=22/26/30.
- Full v2 audit replay passes, including current source hashes.

These are algebraic and implementation checks, not convergence or physics
results. High-degree numerical conditioning, horizon compatibility and a
new fit remain untested. The intended next batch constructs the remaining
horizon constraints in these coordinates and compares their rank/subspace
with the old formulation before any expensive solve. Keep the frozen
equation weights and sampled points unchanged for the first comparison.

## Reproduction and provenance

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_factored_infinity_audit.py --verify
```

Current report: `data/derived/sgb-factored-infinity-audit-v2/report.json`.
Implementation: `scripts/sgb_factored_infinity.py`.
The v1 reports are retained as intermediate evidence from before the
completeness check and output-version change; their script hashes refer to
earlier revisions. The v2 report is the current replay target and retains
current source hashes. No prior fits or failures have been overwritten.
