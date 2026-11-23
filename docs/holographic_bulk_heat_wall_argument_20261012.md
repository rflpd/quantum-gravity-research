# Heat source, metric dependence and boundary constraints

This is a candidate regulated prescription for the existing minimal real
scalar, not a new physical state identification or a completed quantum
gravitational boundary functional. Keep G explicit below; numerics use G=1.

## Definition and order of limits

At wall z=zeta>0, define g0=zeta^2 gamma and H=exp(a Delta_g0),
a=ell^2/2>0, with Delta negative-semidefinite. Hold ell fixed in g0 units
for tangential metric variations. Apply H to each momentum insertion:

```
W = lambda/sqrt(2) integral sqrt(g0) J [(H O_zeta)^2 - reference].
A[J] = H M_J H.
```

At the fixed base geometry, the reference means the same smoothed composite
in the same Dirichlet-wall vacuum, with independent radial point separation
retained where needed. This does NOT yet specify its extension when geometry
is varied; see the decisive [reference gate](holographic_bulk_reference_dictionary_next_20261012.md).
Symmetry follows from self-adjoint H in L2(sqrt(g0)); on the present
positive J, A is also nonnegative. No finite-coupling stability theorem is
being used. H replaces the earlier angular-ring regulator; equivalent
cutoff removal, finite counterterms and interacting normalization remain
to be proved. This is complete tangential smoothing of these source legs,
not removal of every bulk or normal coincidence divergence.

Use Fourier convention fhat(k)=integral exp(-ik.w) f(w) d2w. The smoothed
interior leg is

```
khat(z,k) = sqrt(2*pi*z) exp[-|k|(z-zeta)] exp[-ell^2*k^2/2].
```

H commutes with the fixed-background scalar equation in the open bulk.
Canonical bilinear stress remains conserved there. Minimal stress must
not be replaced with conformally improved stress under metric variation.

One must take z down to zeta after smoothing the interior kernel. The
unsmoothed Poisson kernel has a distributional delta boundary value, even
though its pointwise value away from a source is zero. Its smoothed wall
value is nonzero. This does not impose a second homogeneous Dirichlet
condition on the source tangent: the mixed boundary source replaces that
condition at nonzero lambda. Do not use these smoothed limits to erase the
separate radial delta contact in products of normal derivatives.

## Finite wall stress

Let r=|w-b| and

```
h(r) = exp[-r^2/(2ell^2)]/(2*pi*ell^2)
d(r) = |D|h = 1F1(3/2;1;-r^2/(2ell^2))/(2*sqrt(2*pi)*ell^3)
v = h/(2*zeta)-d, c = sqrt(2*pi*zeta).
```

Then k_wall=c h, k_z=c v, partial_i k=c partial_i h. The unit positive-
action-source tangent, not a classical energy condition, is

```
T_zz(r) = -c^2/sqrt(2) [v^2 - |grad h|^2 + 3h^2/(4zeta^2)]
T_zi(r) = -sqrt(2)*c^2 v partial_i h.
```

All components follow from the same minimal canonical stress. The actual
preparation response is convolution with J, including both reflected
supports. At fixed ell it is finite also on source support. The reported
source-supported samples are not obtained by extrapolating the earlier
source-free formula across its singularity.

Parseval gives A0=integral exp(-ell^2 k^2)d2k/(2*pi)^2=1/(4*pi*ell^2)
and A1=integral |k|exp(-ell^2 k^2)d2k/(2*pi)^2=sqrt(pi)/(8*pi*ell^3).
The gradient contributions cancel the |k|^2 part of the normal stress,
leaving the exact single-source moments

```
N = integral T_zz = -[1/(2ell^2*zeta)-sqrt(pi)/(4ell^3)]/sqrt(2)
integral T_zi = 0
integral w_i T_zj = delta_ij M
M = 1/(4*sqrt(2)*ell^2)-sqrt(pi)*zeta/(8*sqrt(2)*ell^3).
```

For the last result, use integral r^2 h^2=1/(4*pi) and
integral r^2 h |D|h=sqrt(pi)/(16*pi*ell). Each actual-source moment is
multiplied by Jtotal. Translating the source does not change the first
flux moment since its zeroth moment vanishes. Coefficients can change sign
as ell/zeta varies and diverge as cutoff removal is attempted. These are
bare regulated source tangents, not a physical instability or anomaly.

## Global initial-data compatibility

For fixed induced metric in radial gauge, p=q'(zeta) must satisfy

```
tr p = tau = -16*pi*G*zeta*T_zz
div p - grad tau = 16*pi*G*T_zi.
```

The single-source flux is radial, so define F(r)=-integral_r^infinity
T_zr(u) du. It obeys T_zi=partial_i F and integral F=-M. The closed moments
then give

```
tauhat(0) = -16*pi*G*zeta*N = 32*pi*G*M
tauhat(0) + 32*pi*G*Fhat(0) = 0.
```

This removes a directional zero-momentum mismatch in the Fourier solution

```
p_hat(k) = [tauhat+16*pi*G*Fhat] P_L -16*pi*G*Fhat P_T,  k != 0
P_L = k_i k_j/k^2, P_T=delta-P_L.
```

The limit is isotropic tauhat(0)*delta/2. The actual J convolution multiplies
both coefficients by Jhat and preserves the cancellation. A passed moment
test is not a numerical test of every Fourier mode or a horizon condition.

A constructive real-space extension is available. Put Q=tau+32*pi*G*F,
solve Delta chi=Q and set p=-16*pi*G*F*delta+Hess chi. For the radial kernel,

```
A(r) = chi'(r)/r = r^-2 integral_0^r u Q(u) du
p_RR = -16*pi*G*F+Q-A
p_TT = -16*pi*G*F+A.
```

At r=0, A tends to Q(0)/2, giving smooth data. The |D|h tail is O(r^-3),
so Q=O(r^-6), while F decays rapidly. Its zero integral permits
A=-r^-2 integral_r^infinity uQ(u)du=O(r^-6), removing a logarithmic
potential and r^-2 Hessian tail. Compact smooth J convolution preserves
smoothness and integrable falloff. Without zero integral a tensor could
still decay as r^-2, but would not have this absolute-integrability bound.

Tracefree divergence-free homogeneous additions have Fourier support
only at k=0 in the global tempered problem. A smooth decaying class excludes
such polynomial additions. This conditional uniqueness is for the regulated
boundary constraint system, not a uniqueness/regularity theorem for the
global bulk metric or an identification of the physical quantum state.
The real-space construction here is analytic; production tests only its
necessary moments and finite source stress, not a numerical full p field.

## Metric variation cannot hold H fixed

At flat g0, with eta_ij=delta g0_ij and eta=tr eta:

```
delta Delta f = -eta_ij partial_i partial_j f
               -(partial_i eta_ij - partial_j eta/2) partial_j f
delta H = integral_0^a exp[(a-u)Delta] (delta Delta) exp[u Delta] du.
```

The latter follows by differentiating the heat evolution and solving the
inhomogeneous linear equation; replacing it by a commuting product is
not valid for a nonconstant metric. At fixed scalar J, before reference
subtraction the full source variation is

```
delta W/lambda = 1/sqrt(2) integral sqrt(g0) [
 (tr eta/2) J(HO)^2 + 2J(HO)((delta H)O+H delta O)].
```

The reference variation has to be derived in the declared geometric family;
equality of reference values at the base geometry does not determine it.
delta O includes the renormalized normal-momentum variation and any
specified regulator/embedding dependence. None of these terms is discarded
using a classical mixed condition inside coincident quantum products.

For the independent finite matrix check, transform scalars to half-densities
q=det(g0)^(1/4) O. The symmetric Laplacian is
Lbar=m^-1/2 partial_i(m g0^ij partial_j)m^-1/2, m=sqrt(det g0).
At flat metric its variation is

```
delta Lbar = -(eta/4)Delta - Delta(eta/4)
             + partial_i[(eta delta_ij/2-eta_ij)partial_j].
```

The discrete experiment differentiates this operator and q, at fixed O,
using the matrix-exponential Frechet derivative; it independently finite-
differences the metric-dependent operator and functional. This tests
noncommuting heat/measure variation algebra, not quantum covariance,
continuum convergence, diffeomorphism Ward balance or reference subtraction.

Internal review clarified that the saved `measure_term` and `heat_term`
are contributions in half-density variables, not individually the scalar
volume and delta H terms. The total is identical. A separate postproduction
scalar split gives volume=-.193112753724721, heat=-.009801524940228 and
relative scalar-heat omission .04830377145. The original half-density heat
omission .04360371316 must not be relabeled as omission of scalar delta H.

## Background and remaining scope

Read October12: Vassilevich's [Heat kernel expansion: user's manual,
v3](https://arxiv.org/html/hep-th/0306138v3), especially its treatment of
operator/metric variations and effective actions. It provides established
background, not a novelty claim or validation of our specific finite-wall
dictionary. Our displayed derivative follows directly from heat evolution.

Next evaluate the complete regulated quantum boundary/reference variation
and match its tensor to the radial metric momentum. A global bulk solution
must use the same heat source and admissible regularity class. Removal of
ell and zeta, finite counterterms, state normalization, physical mixed
correlator, actual modular/QES terms and the complete entropy sum remain
unfinished. Do not silently transfer this regulator to replica data.
