# Ordered charge transfer for the actual infrared completion

## Result

The nonradial tensor-H1 representative constructed in cap_infrared has
the same spatially exhausted radial Hamiltonian charge as the actual
conformal candidate at every fixed z>=w. It therefore inherits the earlier
vanishing inner charge in the order spatial exhaustion then z->infinity.
This is a calculation of one charge, not an assertion that every end or
source/reference contribution is invariant under the same transformation.

Previous goal turn: progress, with a reviewed finite-wall H1 construction
and an actual-source infrared diagnostic. This turn supplies the previously
missing charge comparison for that construction. Goal remains ACTIVE.

## Full Lie current

On the time-reflection slice gamma=z^-2*(dz^2+dx^2), the already derived
lower-radial-face physical-metric current density is

    D(h)=hzz+2*hxx+z*partial_z hxx-z*partial_x hzx,
    Q(z;L)=integral chi_L(x)*D(h) dx/(16*pi*G),
    chi_L(x)=exp(-x^2/(2*L^2)).

For arbitrary contravariant spatial vector v, direct Lie differentiation
gives

    D(Lie_v gamma)=partial_x B,
    B=(partial_z v^x-partial_x v^z)/z.

The hzz and hzx terms are required for this cancellation. In particular,
using only qxx'/z for the nonradial completion would be incorrect.
The background slice has zero extrinsic curvature; its spatial metric
has no time dependence and no mixed time-spatial components. Thus the
normal-time component of the full vector contributes zero to the induced
spatial Lie tensor on this slice. This does not settle the momentum or
the action contribution on a time join, nor establish Lorentzian contour
analyticity of the completed metric.

For the actual Xi of cap_infrared, with F'=dF/d(pz),

    Bhat=(f'*epsilon_x*F+f*epsilon_x*p*F')/z
         -(f'*z/2+2*f)*i*P_x*sigma.

For each fixed finite z>0 this is L1 in the two external momenta:
epsilon*F excludes p<1/z and has rapid ultraviolet decay; epsilon*p*F'
is bounded on its compact annulus; P_x*sigma is bounded locally and
rapidly decreasing at infinity. The possible directional limit of sigma
at p=0 does not obstruct any of these L1 statements.

Fourier inversion and the Riemann-Lebesgue property imply B is bounded
and B(x,y)->0 as x->+/-infinity for each fixed y. No analyticity or
momentum differentiability at zero is assumed here.

## Spatial exhaustion and order of limits

For every fixed z, integration by parts with the Gaussian gives

    integral chi_L*partial_x B dx=-integral chi_L'*B dx.

After x=L*t the integrand on the right is t*exp(-t^2/2)*B(L*t,y).
For almost every t it tends to zero and is dominated by the integrable
function |t|*exp(-t^2/2)*||B||infinity. Hence the integral tends to zero.
This avoids assuming absolute spatial integrability of the charge density
or a rate uniform in z. Bounded derivatives at each z justify the finite-L
integration by parts without a residual Gaussian endpoint term.

Since hreg=hD-Lie_Xi g, the result is

    lim_(L->infinity) Qreg(z;L)=lim_(L->infinity) QD(z;L),
    |lim_(L->infinity) Qreg(z;L)|<=7*M/(sqrt(2)*pi*z^4),
    lim_(z->infinity) lim_(L->infinity) Qreg(z;L)=0.

Here M is the total absolute mass of the two cap sources and the middle
bound is inherited from the actual candidate proof, not from H1 alone.
An arbitrary joint exhaustion in z and L has not been established.
The metric is unchanged throughout the wall collar, giving the separate
direct equality of wall tensors and all normal jets.

## Negative control

Take v^z=0 and v^x=z^2*tanh(x)/2. Then B=tanh(x),
D(Lie_v gamma)=sech(x)^2, and its spatial integral is2. The change in
charge is1/(8*pi*G), before any subtraction sign. This vector is not in
the decay class of the actual completion. It disproves an unrestricted
claim that every pure Lie perturbation has zero radial charge.

## Consequence for the finite-wall problem

The reviewed finite-wall uniqueness theorem in
holographic_bulk_dirichlet_uniqueness_argument_20261013.md now has an
existence representative for this filtered source with the conformal
candidate's induced wall data, without the isotropic-epsilon assumption.
In its declared tensor-H1 class, another smooth solution with the SAME
forcing and wall data differs by a wall-zero H1_0/H2 vector. Its canonical
bulk conserved-stress pairing vanishes by the existing theorem. This is
uniqueness in that mathematical quotient, not an identification of every
such vector with a physically uncharged transformation.

The next physical gate is to derive these wall data from the prepared
action/collar, including the explicit source/reference variation and
normal contacts, rather than stipulating them because the interior
problem is solvable. The source-dependent q'(0) term and its counterterms
must be matched. No complete state identification, modular-Witten surface
term, missing matter contribution or unfitted entropy sum is supplied by
the current identity. Do not repeat zero-charge tests as a substitute.

## Evidence

Script: scripts/holographic_bulk_cap_charge_transfer.py.
Test: tests/test_holographic_bulk_cap_charge_transfer.py.
Report: data/derived/holographic-bulk-cap-charge-transfer-v1/report.json.
SHA256: 5d7252cad81136e21359b00bf25518a7a3b9e94ed826df36ae8d3fbc407c9c55.
Four symbolic gates, the focused test and full replay with six immediate
input hashes pass. These tests support the exact identities; the Fourier
L1 and exhaustion arguments above supply the infinite-domain conclusion.
No full-project suite pass, novelty or external peer review is claimed.

Cicero (01a13a1b-c052-77c0-9d14-1677ced91d94) checked the identity,
actual primitive, L1 Fourier argument, dominated exhaustion, normal-time
qualification and charged counterexample. It accepted the ordered charge
transfer, explicitly not a finite-L or absolute-density bound. Read-only
analytic review; no reviewer test rerun. All owned production/replay/test
sessions are terminal. Reviewer completed and closed.
