# Physical nonuniform boundary operator: results

Previous turn PROGRESS: uniform quantum metric response and declared local
subtraction. This turn derives the first nonuniform scalar boundary
operator for a cutoff graph in unchanged AdS, replacing the unphysical
arbitrary product-metric extension. Full objective remains ACTIVE.

## Established result

[Derivation](holographic_bulk_physical_dn_argument_20261012.md): for
Z=zeta-epsilon*zeta*omega(x), induced delta g0=2*omega*I, fixed reference
O_zeta normalization and the declared DN finite part,

```
deltaD_eff=-zeta*[D*omega*D+div(omega*grad)]-.5*{omega,D}.
```

The scalar action on the graph has an extra term proportional to
(sqrt(1+|grad Z|^2)-1), starting at second order. It supplies no missing
linear counterterm here. Scalar covariance and surface measure give the
two sqrt(Z/zeta) weights; omitting them changes the operator.

Constant omega reproduces -omega*D. Fixed-mode zeta->0 gives the conformal
half-density law, not the intrinsic sqrt(-Delta_g0) response. Their
nonuniform difference is nonlocal; local contact adjustment cannot equate
these different bulk extensions. This is not a breakdown of GR or a new
shape-calculus result.

## Numerical and provenance evidence

[Main protocol](holographic_bulk_physical_dn_protocol_20261012.md),
[script](../scripts/holographic_bulk_physical_dn.py),
[report](../data/derived/holographic-bulk-physical-dn-v1/report.json):
six gates/full fresh replay pass. A harmonic collocation solve on the
actual deformed graph constructs the finite-amplitude DN operator without
using its predicted derivative. For the declared smooth probe at grid17:

- Derivative errors at steps.001,.0005:3.17227e-8,7.93166e-9.
- Uniform-limit action error:5.57845e-11.
- Induced-metric derivative error:1.94429e-8.
- Using the intrinsic product-metric operator changes the probe action
  by relative.3441716054; omitting weights changes it by.9961412255.

Those last numbers describe this chosen probe, not the actual quantum
source or a universal fractional error.

Main report SHA256:
`f69ea7cff62de8540b03fb38c69e9f448ae997b66c9701cfd9f7dcd3ced8c8c1`.

Independent review correctly limited two main gates: the named spectral
resolution check compares ANALYTIC coefficients, not solved graph actions;
the symmetry check is of the ANALYTIC derivative. The coefficient metric
is an unnormalized Euclidean norm, not the stated RMS. Frozen artifacts
remain unchanged and their passing status is not expanded beyond scope.

[Separate numerical protocol](holographic_bulk_physical_dn_numeric_protocol_20261012.md),
[script](../scripts/holographic_bulk_physical_dn_numeric.py),
[report](../data/derived/holographic-bulk-physical-dn-numeric-v1/report.json):
four gates and full fresh replay pass. It checks solved operators:

- Actual finite-difference action grid13/17 relative change:1.83404e-11.
- Projected numerical derivative Hermiticity, grid17:at most9.26196e-12.
- Projected finite graph at epsilon=.1, grid13/17 difference:3.81134e-14.
- Its grid17 Hermiticity residual:3.83835e-15.

Follow-up report SHA256:
`aea1a4ef1c237aae94d7f3fce3aebdb8cdf3b77144dd90e41440d048171e5c43`.

All12 immediate provenance hashes across reports match. Five focused
tests pass: three main tests plus two post-review transported-null tests.
Supplemental null-test file SHA256:
`9a4ca11aaf0fc61da7e909080a944b4d01d8a09bc3f1395d38058402dd7fa498`
for `tests/test_holographic_bulk_physical_dn_null.py`; this separate file
is not part of main report provenance. Full project suite not rerun.

## Review and scope

Boole (01a1308f-836d-7d60-94a3-4487650f4a6c) independently reviewed the
action, kernel pullback, shape derivative, normalization, induced geometry
and main implementation. No sign/weight errors; review identified the
validation-scope gaps addressed above. Reviewer did not rerun production
or independently review the numerical follow-up. Review is internal,
not external specialist validation. All calculations/replays exited and
reviewer closed at this checkpoint.

The Fourier multiplication matrix is cyclic sampled multiplication, not
a universal continuum Galerkin construction. Wrapped high modes do not
obey the continuum product rule. The chosen derivative probe is resolved
on all three grids, and the added checks project onto a fixed low-mode
band. Do not claim unrestricted operator-wide convergence or symmetry.

The periodic DN map uses bounded constant harmonic extension. Its weighted
null vector is (Z/zeta)^(-1/2)*sqrt(q), with tangent omega/2. Projecting
out the coordinate constant destroys the intended derivative. This is an
infrared control, not a full noncompact vacuum construction.

DN finite part does not remove the requirement to transport radial
smearing and contact subtraction under shape changes. The local
div(h*grad) piece is a required shape term, not an optional contact.
The geometric result is not the complete gravitational action derivative,
backreacted state metric, source quantum trace or entropy coefficient.

## Next calculation

Use the derived physical deltaD_eff in
sqrt(2)*pi*[Tr(deltaS*D)+Tr(S*deltaD_eff)]+delta r/sqrt(2).
Both heat legs depend on the induced metric: delta Lbar=-{omega,Delta}.
Keep scalar J and chi transport explicit. Integrate the quadratic profile
responses with the actual compact source and both caps. For the DN term,
cross-check the Fourier calculation with the real-space weighted stress
expression in the argument; do not superpose coherent legs.

Choose a nonconstant reflected probe, such as omega=cos(p*x), to retain
the cap symmetry while testing geometry dependence. Specify physical
period/plane limits, source quadrature and momentum resolution separately.
Audit the short-distance response for additional local geometric
subtractions; the uniform identity term has not proved sufficient on a
nonuniform moving surface. Transport the radial contact along the same
shape path before comparing with physical Einstein constraints.

Only then identify the response for the selected modular graviton and
vertical QES contribution. Interacting state/reference mapping, missing
matter term and complete unfitted entropy sum remain original obligations.
