# Finite-heat cap requires nonzero integrated wall data

## Result and remaining assumptions

For the actual ell=.16 cap source at the pilot wall w=.08, the computed
collar matter energy is approximately -0.001352925 (G-independent),
and the necessary integrated q_xx wall offset is +0.000154325 (G=1).
This uses the same cap filter and source, without a zero-heat substitution
or fitted coefficient. Independent refinement changes are below 9.4e-7
relative. These are empirical quadrature checks, not certified global
error bounds or a computed physical gravitational entropy.

The offset follows from the matter source and gravitational constraint,
conditional on a zero inner constraint charge, fixed conformal boundary
and the same admissible radial frame. It is NOT an independently sampled
metric and does not determine the full boundary tensor or canonical time
momentum. Under those conditions the finite-wall rule q_ij(w)=0 is
incompatible with this necessary integrated datum. Changing the wall,
clock, boundary frame or homogeneous gravitational branch must be
accounted for explicitly, rather than treating the discrepancy as gauge.

## Full linear matter energy at finite heat

Let L be a same-cap scalar leg, m^2=-3/4, and set L=sqrt(z)*chi.
The spatial Klein-Gordon operator on L^2(dz dx/z) is

    A_L = -partial_z^2 + z^-1 partial_z - partial_x^2 - 3/(4*z^2).

Conjugation by sqrt(z) gives A_chi=-partial_z^2-partial_x^2 on the
flat half-plane with Dirichlet boundary condition at z=0. This is the
standard Delta=3/2 reflecting scalar domain, not a change to the stress
tensor or an improved coupling. The Euclidean leg has positive-frequency
Lorentzian continuation chi_t=-i sqrt(A_chi) chi. The support gap
a>=d/2, d=tanh(.25), supplies exponential spectral damping and hence
the operator/form domains needed here. Real spatial/temporal smearing
keeps chi(t=0) real, so the same-cap products are bilinear, not absolute
squares of time derivatives.

The exact spatial canonical-energy identity is

    (L_z^2+L_x^2-3*L^2/(4*z^2))/z
      = chi_z^2+chi_x^2 + partial_z[chi^2/(2*z)].

For the gapped cap legs chi=O(z) at z=0 and has decaying large-distance
tails; the full-domain surface term vanishes. Their finite moments and
the compact source integral justify the full energy pairing. The
Dirichlet operator identity then gives

    integral dz dx Btt/z
      = (1/2) integral [-(sqrt(A_chi)chi)^2+chi*A_chi*chi] = 0.

This is linear vacuum-to-two-particle energy. It neither makes the
quadratic state energy vanish nor computes a renormalized metric charge.
For a finite collar the surface term MUST be retained; the numerical
calculation below uses the original canonical stress directly.

## A sign theorem that does not use quadrature

At t=0, write D=z^2+r^2+a^2 and average with the positive normalized
kernel-smearing weights. Define mu=<1/D>, nu=<a/D>, rho=<r/D>.

    L_z/L=1.5/z-3*z*mu, L_t/L=-3*i*nu, L_x/L=-3*rho,
    2*Btt/L^2 = 1.5/z^2-9*mu+9*z^2*mu^2+9*rho^2-9*nu^2.

Cauchy-Schwarz gives nu^2<=<a^2/D^2><=mu, and
mu<=1/(z^2+(d/2)^2). Dropping the nonnegative terms yields

    2*Btt/L^2 >= 1.5/z^2-18/(z^2+(d/2)^2) > 0
    for 0<z<d/(2*sqrt(11)).

Thus the actual source factor -2*sqrt(2) makes the collar energy strictly
negative and the necessary wall offset positive for all such walls,
at every finite heat length. This is a sufficient SMALL-WALL condition
(about .0369), not a sign theorem at the pilot wall .08. The latter is
checked numerically below. Integrability in x follows from the gap,
Gaussian convolution and the unsmeared |x|^-3 kernel tail.

## Actual pilot-wall calculation

Use the exact spatial Fourier transform from the protocol. Temporal cap
integration and spatial heat act on each of U, Uz, Ua before squaring.
The x-center phase cancels after the integrated bilinear pairing at
opposite spatial momenta, so the full source sum depends on its time
centers; it has not been replaced by a point source. Positive-k Parseval
gives the canonical integrated energy density e(z). With E_full=0,

    Q(z)=Q(infinity)-integral_0^z e(s) ds,
    integral dx q_xx(w,x,0)
      = 8*pi*G*Q(infinity)*w^2 - 8*pi*G integral_0^w (w^2-s^2)e(s) ds,

where integral q_xx(0)=0 is imposed. The first term is explicit: a
homogeneous inner charge can change the answer. Numerical results quote
the second term only, with Q(infinity)=0. Renormalized action/charge
matching must establish the admissible gravitational branch; this source
calculation does not do so by itself.

The baseline uses source24, 8 nodes per temporal panel, 32 transition
nodes, 96 spatial momentum nodes to k=120, and 12 radial nodes. The
source32 result is -0.0013529245873192522 for collar energy and
+0.0001543250451194815 for the wall offset. Separate changes:

| Refinement | Relative energy change | Relative wall change |
| --- | ---: | ---: |
| Source24 to32 | 9.15e-7 | 9.39e-7 |
| Temporal8/32 to12/48 | 1.14e-13 | 1.80e-14 |
| Momentum96 to144 | 2.65e-7 | 2.51e-7 |
| Momentum cutoff120 to180 | 6.87e-7 | 6.50e-7 |
| Radial12 to20 | 7.77e-16 | 6.66e-16 |

Increasing the momentum cutoff at fixed node count also changes node
spacing, so that row does not isolate an omitted-tail error. Temporal
integration stops 10 Gaussian widths above the largest source time
center, without renormalizing retained weights. No interval-certified
quadrature error or finite-heat full metric is claimed.

## Reproduction and next decision

Run with system Python and OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1:

    python3 scripts/holographic_bulk_finite_cap_wall.py --verify
    python3 -m unittest discover -s tests -p 'test_holographic_bulk_finite_cap_*.py'

Report: data/derived/holographic-bulk-finite-cap-wall-v1/report.json.
SHA256: e46a218332fc7e195bd4a5959ac223c1ac00a8e40708a5c23aaebaf630b971af.
The three production gates passed. Source/heat/momentum/radial refinements
are separate; the unsmeared Fourier normalization has maximum relative
error 7.35e-8 against the earlier exact spatial integral. No full-suite
claim or novelty claim.

Next derive the renormalized boundary charge in the fixed preparation
frame to establish the allowed inner charge and homogeneous completion.
Then obtain the full finite-heat wall tensor and canonical TIME join
data from the preparation/action. Do not run more source-identity checks
as a substitute for that missing gravitational state calculation.

## Review and retained limitations

Turing (01a1362e-3da5-7eb3-bc8a-e0d1ed8538a0) performed a read-only
internal audit of the kernel, Parseval factors, source smearing, spatial
operator and wall constraint. It found no normalization/sign error and
ran the original three focused tests, not production. Its conclusion
was conditional necessary wall data, not a prepared metric. The review's
displayed moment formula included an extra z in its left side; direct
substitution gives 2*Btt/L^2 as printed in the derivation above (or
2*z*e_local/L^2 if e_local=Btt/z). That transcription is not adopted.

The kernel implementation is restricted in practice to positive momentum
nodes. Calling it at k=0 yields NaN from 0*K1(0), although its removable
limit is sqrt(2/pi)/(z^2+a^2). Gauss nodes exclude zero, so the saved
calculation is unaffected. Future endpoint-inclusive integrations must
implement the limit and derivative limits explicitly. The frozen v1
source and report are not silently changed to conceal this limitation.

The supplementary symbolic tests initially failed one assertion because
SymPy represented equal rational expressions differently:
`-3*(-a^2+11*z^2)/(2*z^2*(a^2+z^2))` versus its expanded numerator.
Replacing structural equality by simplification of their difference
corrects the test, not the claimed bound. No production gate failed.
This failure is retained here; the supplement is not an input to the
already frozen production report.

After that test-only correction, all seven finite-cap-pattern tests pass.
Full production replay with six input hashes passes. Supplement test
SHA256: a4ce3d809cc61c16f55f6ea333484a06a2ee6e259ce710050639bc8b3e352118.
Reviewer closed; all owned production, replay and test sessions terminal.
The full research goal remains active; no full-order entropy result.
