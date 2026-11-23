# Boundary energy dictionary and preparation-variation obstruction

## What is established

The linear gravitational boundary stress equals the earlier constraint
flux in the fixed radial frame. The gap between the cap endpoints and
the joining slice does NOT eliminate metric dependence of the global
heat regulator. Both statements are tested below. They do not yet fix
the inner charge of the actual covariantly prepared gravitational state.

## Declared gravitational action and charge

Use the existing Lorentzian bulk action, plus

    S = integral sqrt(-g)(R+2)/(16*pi*G)
        + integral_boundary sqrt(-gamma)*(K-1)/(8*pi*G),
    n=-z*partial_z, K_ij=Lie_n gamma_ij/2.

The GHY term implements timelike Dirichlet variation; the volume
counterterm removes the Poincare vacuum stress. This fixes the lower-index
conjugate tensor to

    tau_ij=(Ktrace*gamma_ij-K_ij-gamma_ij)/(8*pi*G).

This is the standard boundary prescription of
[Balasubramanian and Kraus, sections 2-3](https://arxiv.org/abs/hep-th/9902121),
with their Theta=-K convention translated. Their equations22-23 provide
a separate radial-coordinate check. The pinned v5 PDF, extracted text,
URLs and hashes are stored under holographic-bulk-boundary-charge-v1.
No result about the present cap preparation is attributed to that paper.

Write gamma=z^-2(eta+epsilon*q), eta=diag(-1,1), with arbitrary tt,tx,xx
components. Direct symbolic expansion gives tau_vac=0 and

    delta tau_ij = [q_ij' - eta_ij tr(eta^-1 q')]/(16*pi*G*z),
    delta tau_tt = q_xx'/(16*pi*G*z).

On the background cutoff slice sqrt(sigma)=1/z and u^t=z; their product
is one. Variations of these weights multiply zero vacuum stress. Thus
the linear gravitational charge for the fixed clock xi=partial_t is

    H_grav(z)=integral dx delta tau_tt=Q(z).

This is a radial boundary charge, not the canonical TIME momentum or a
claim of exact finite-wall conservation beyond linear order. At the
source-free joining slice the normalizable cap leg L=O(z^(3/2)) makes
the local phi^2 scalar counterterm's lower-index stress O(z), which
vanishes at the conformal boundary. This does not discard nonlocal
source/reference terms. Fixed boundary metric, vacuum subtraction and
clock remain essential; a large boundary coordinate change is not free.

## Why this does not yet select the inner charge

The Hamiltonian constraint gives Q(0)-Q(infinity)=E_full. The verified
linear same-cap matter result E_full=0 therefore equates the two charges;
it does not prove either charge is zero. The normalized state's canonical
vacuum-subtracted Hamiltonian also has zero linear expectation. Using
that second statement to set Q(0)=0 requires identifying the canonical
insertion, not merely taking a total derivative of a metric-dependent
preparation functional.

The existing cap action uses S_g=sum chi H_g J H_g chi, with a covariant
heat kernel. Holding scalar J and chi fixed does not hold S_g fixed.
The [earlier transported variation](holographic_bulk_cap_weyl_argument_20261012.md)
already requires both Duhamel heat derivatives and a reference derivative.
At source-linear order its regulated form is

    W1=-Tr(S_g C_g)/sqrt(2)+r_g/sqrt(2),
    delta W1=-Tr[(delta S)C+S delta C]/sqrt(2)+delta r/sqrt(2).

Measure, normal-momentum, embedding and radial-contact pieces must be
included in the declared transported quantities. A canonical insertion
at fixed preparation and this TOTAL derivative are different operations.
Do not add the explicit heat variation to Brown-York as a new physical
charge by fiat; doing so may double count the insertion derivative.
Nor may it be dropped just because external scalar insertions have a gap.

## Explicit support counterexample

Consider g0=e^(2*epsilon*sigma(y))*delta in two boundary dimensions,
transported to the fixed half-density space. Then

    Lbar=e^-epsilon*sigma Delta e^-epsilon*sigma,
    delta Lbar=-sigma Delta-Delta sigma.

Take its kx=0 sector, heat time s=ell^2/2 with ell=.16, and b=-d with
d=tanh(.25). Let sigma(y)=exp[-1/(1-(4y/d)^2)] in |y|<d/4 and zero
outside. The geometry changes entirely inside the external cap gap;
chi(b)=1 at both endpoints. For G_u(r)=exp[-r^2/(4u)]/sqrt(4*pi*u),

    delta H_s(b,b)=-integral_0^s du integral dy sigma(y)
       * G_(s-u)(b-y)*G_u(y-b)
       * [(y-b)^2/(4*u^2)-1/(2*u)
          +(y-b)^2/(4*(s-u)^2)-1/(2*(s-u))].

The minimum (y-b)^2 is (3*d/4)^2=.03374165, greater than 2*s=.0256.
Both second-derivative factors are positive, so this response is strictly
negative. Multiplying external endpoints by chi does not remove it.
Numerically delta H=-.015560036093589316; divided by H_s(b,b), the
response is -.006240516228235181 per unit conformal variation. The
64-to96 quadrature change is 4.71e-12 relative. A separate periodic
matrix realization of the same metric family agrees with central
finite differences at relative1.09e-9; it is not a continuum-grid error
bound or a matching normalization of matrix and continuum kernels.

This conformal, kx=0 probe is an operator-support counterexample. It is
NOT the actual source-integrated boundary lapse response, a measured
energy correction, or proof that the complete source/reference response
survives all cancellations. It invalidates only the support-based shortcut.

## Next substantive calculation

Evaluate the explicit preparation response for a localized lapse probe
delta g_tautau=2*epsilon*f_eta(tau)*v_R(x) inside the cap gap. Retain
finite heat and radial regulators. Compute both heat-leg derivatives in
delta S; keep reference, contact, normal and embedding derivatives in
the same prescription. Distinguish this from S delta C, whose covariance
variation needs the physical gravitational extension, not a generic
curved product-cylinder ansatz. Match the resulting insertion identity
before applying the state's zero-linear-energy target to Q(0).

The finite-heat wall offset remains conditional. No source-independent
counterterm or arbitrary homogeneous mode may be fitted to cancel it.
The full wall tensor, time-join data, selected modular/QES surface term
and order-G entropy sum remain open.

## Verification and review

Seven gates and three focused tests pass. Report:
data/derived/holographic-bulk-boundary-charge-v1/report.json.
SHA256: 8099967e39762ee4eb3d0f70c8c7446d646f1a07e28691b0f24740b693b9715e.
Run system Python with OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1:

    python3 scripts/holographic_bulk_boundary_charge.py --verify
    python3 -m unittest discover -s tests -p test_holographic_bulk_boundary_charge.py

Zeno (01a13633-34c1-7d40-a0ef-31a84da778cf) independently audited the
interpretation issue and existing action/source documents read-only.
It confirmed that the endpoint gap does not localize Duhamel variation,
and recommended the localized lapse insertion test. It did not audit
the newly written implementation or rerun its production/tests. This
is internal AI review, not external validation or novelty evidence.

Full fresh replay with seven provenance hashes passes. Reviewer closed;
all owned production, replay and test sessions terminal. Goal ACTIVE.
