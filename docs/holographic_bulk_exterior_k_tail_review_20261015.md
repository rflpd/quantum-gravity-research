# Ideal exterior k-strip tail: independent math review

2026-10-15. Only this document was written. No production evaluator, numerical
field, report generator, frozen-input edit, or process control was run. The
optional calculation below used stored JSON arrays and small interval sums.

## Finding and target

All proposed constants and inequalities are valid for the stated ideal target,
with absolute values on field/derivative errors, Euclidean gradient norm, and
the full 3-by-3 Frobenius tensor norm. The bounds decrease with depth on
z >= R, not merely at the sampled depths. Their values at R give uniform
pointwise ideal k-strip error bounds over all z >= R and all planar locations.
Two particularly useful improvements are to retain the depth exponential in
the k integral and to bound the combined quadratic gradient tensor directly.

The target is the frozen 72-atom positive radial36 measure in
`data/derived/holographic-bulk-exterior-atomic-tail-bridge-v1/report.json`, with
exact N = sqrt(2*pi), exact continuous capped-Gaussian boundary transforms,
and original source64 two-cap weights. See the atomic-tail review and results
documents dated 20261015. Radial36 means 36 nodes in each of two intervals.
The stored binary a_j and r_j are treated as exact reals; a_j > 0 and
0 < r_j < R = float(.4). No extra radial normalization is applied.

Let ell = float(.16), K > 0, h_j^- = z-r_j, h_j^+ = z+r_j, and p = hypot(k,q).
All proofs also hold for exact decimal ell=.16 and R=.4 if those are chosen
consistently; the numerical illustration uses the stored binary parameters.
For one boundary leg centered at b, write

```text
f_y,b(u) = exp(-(u-b_y)^2/(2*ell^2))/(sqrt(2*pi)*ell) * cap(u),
fhat_y,b(q) = integral_R exp(-i*q*u) f_y,b(u) du,
P(z,p) = N/2 sum_j a_j [exp(-p*h_j^-) + exp(-p*h_j^+)],
psi(z,x,y) = integral_R^2 dk dq/(2*pi)^2
             exp(i*k*(x-b_x)+i*q*y) exp(-ell^2*k^2/2) fhat_y,b(q) P(z,p).
```

Here 0 <= cap <= 1, so the capped normalized Gaussian has mass m_b <= 1.
It is not renormalized after capping. Consequently |fhat_y,b(q)| <= m_b <= 1
for every real q, including the reflected cap. No Gaussian decay in q is
assumed for the capped transform.

Define psi_K by restricting only k to [-K,K], while q remains on the whole
real line, and delta psi = psi-psi_K. Both fields and their jets are real by
Fourier conjugate symmetry. For z >= R > max r_j, the positive depth gap
gives absolute integrability of every first derivative used here and permits
differentiation under the integrals. This includes the ideal endpoint z=R,
although the current Fourier implementation accepts only z>R.

## Measures and first-derivative tails

For h>0, p >= (|k|+|q|)/sqrt(2) gives

```text
integral_R dq/(2*pi) exp(-h*|q|/sqrt(2))       = sqrt(2)/(pi*h) = A0(h),
integral_R dq/(2*pi) |q| exp(-h*|q|/sqrt(2))   = 2/(pi*h^2)    = A1(h).
```

Dropping the remaining factor exp(-h*|k|/sqrt(2)) is conservative. With
E0 = exp(-ell^2*K^2/2), the one-sided k integrals obey

```text
integral_K^infinity exp(-ell^2*k^2/2) dk <= E0/(ell^2*K) = B0,
integral_K^infinity k exp(-ell^2*k^2/2) dk = E0/ell^2 = B1.
```

The first inequality follows by replacing 1 by k/K in the integrand. Both
k signs, with measure dk/(2*pi), give Bn/pi. Multiplication by N/2 in P
therefore gives exactly N/(2*pi), not N/pi or N/(4*pi), in the following
definitions:

```text
C0(z) = sum_j a_j [A0(z-r_j)+A0(z+r_j)],
C1(z) = sum_j a_j [A1(z-r_j)+A1(z+r_j)],
e0 = N/(2*pi) B0 C0,
ex = N/(2*pi) B1 C0,
ey = N/(2*pi) B0 C1.

|delta psi| <= e0,
|delta psi_x| <= ex,  |delta psi_y| <= ey,
|delta psi_z| <= ex+ey.
```

The last line uses partial_z P = -p P and p <= |k|+|q|. It bounds the
absolute radial derivative, without assuming a sign for the Fourier field.
The same majorants work at every x,y and every source center. Positive-quadrant
pairing in `ExteriorFourierRing.jets` uses wk/pi and wq/pi consistently with
this full-plane convention; it does not change the image coefficient N*a_j/2.

## Physical jets and full-field bounds

Use precisely the coordinate gradient of the physical scalar in the question
and implementation, in order (z,x,y):

```text
L = sqrt(z)*psi,
g = grad L = sqrt(z)*(psi_z+psi/(2*z), psi_x, psi_y).
dF = sqrt(z)*e0,
dG = sqrt(z)*sqrt((ex+ey+e0/(2*z))^2 + ex^2 + ey^2).
```

Thus |L-L_K| <= dF and ||g-g_K||_2 <= dG. Taking just ex+ey as the
physical gradient error would omit both the rescaling derivative and the
other gradient components. No additional orthonormal-frame factor z is
implicit in these definitions.

Set J_n(z) = sum_j a_j/(z-r_j)^n. Polar integration, after discarding both
boundary transform factors in absolute value, yields

```text
integral_R^2 d^2k/(2*pi)^2 exp(-h*p)   = 1/(2*pi*h^2),
integral_R^2 d^2k/(2*pi)^2 p exp(-h*p) = 1/(pi*h^3).
```

The Euclidean norm of the Fourier derivative multiplier (-p,ik,iq) is
sqrt(2)*p. The two image depths are at least z-r_j. Hence

```text
|psi| <= U = N*J2/(2*pi),
||grad psi||_2 <= V = sqrt(2)*N*J3/pi,
|L| <= F = sqrt(z)*U,
||g||_2 <= G = sqrt(z)*(V+U/(2*z)).
```

These prove the proposed F and G with their stated constants. They also bound
|L_K| and ||g_K||: restricting the positive absolute-integral majorants to a
strip cannot increase them. This last observation is specific to these
Fourier majorants and must not automatically be transferred to a sharper
real-space bound.

## Quadratic source propagation

For one leg, the implemented source is exactly

```text
T(L,g) = -sqrt(2) [g*g^T - I*|g|^2/2 + 3*I*L^2/(8*z^2)].
```

In particular the L^2 coefficient inside brackets is positive. Let d=g-g_K.
Using ||g_K|| <= G+dG gives

```text
||g*g^T-g_K*g_K^T||_F <= (2*G+dG)*dG,
abs(|g|^2-|g_K|^2) <= (2*G+dG)*dG,
abs(L^2-L_K^2) <= (2*F+dF)*dF.
```

Since ||I_3||_F=sqrt(3), the proposed bound is valid:

```text
DT_leg = sqrt(2) [ (1+sqrt(3)/2)*(2*G+dG)*dG
                  + 3*sqrt(3)/(8*z^2)*(2*F+dF)*dF ].
```

The original source is a weighted sum of individual leg tensors; each leg's
radial sum is formed before squaring, preserving radial cross terms. With
nonnegative original two-cap weights and W = 2*sum(one-cap source64 weights),

```text
||T_source - T_source,K||_F <= W*DT_leg,
|S_source - S_source,K| <= sqrt(2)*W*(2*F+dF)*dF,
S_source = -sqrt(2)*sum_b w_b*L_b^2.
```

Thus W multiplies once, not twice or as W^2. Do not normalize W to one,
square a sum of source legs, or insert another 1/Q36. With signed source
weights a total-variation mass would be required instead. The scalar-square
bound includes the implementation's -sqrt(2) coefficient, not just L^2.

## Simple improvements

### Retain depth damping in the strip

For each image depth h put c=h/sqrt(2) and E=exp(-ell^2*K^2/2-c*K). Then

```text
D0(h) = E/(ell^2*K+c),
D1(h) = E/ell^2,
integral_K^infinity exp(-ell^2*k^2/2-c*k) dk <= D0(h),
integral_K^infinity k exp(-ell^2*k^2/2-c*k) dk <= D1(h).
```

For D0 use the convex exponent inequality
ell^2*k^2/2+c*k >= ell^2*K^2/2+c*K+(ell^2*K+c)*(k-K).
For D1 use exp(-c*k) <= exp(-c*K) and the exact B1 integral.
Replace B0*A0(h), B1*A0(h), B0*A1(h) in each individual image contribution
by D0(h)*A0(h), D1(h)*A0(h), D0(h)*A1(h), respectively. All subsequent
formulas are unchanged. D0<=B0 and D1<=B1. This requires only 144 scalar
depth contributions per z and keeps the near-endpoint atomic weights intact.
Replacing every depth by z-R would lose much of this gain at R.

### Combine the gradient tensor before bounding it

Let Q(g)=g*g^T-I*|g|^2/2, m=(g+g_K)/2, and d=g-g_K. Directly,

```text
Q(g)-Q(g_K) = m*d^T+d*m^T-I*(m dot d),
||Q(g)-Q(g_K)||_F^2 = 2*|m|^2*|d|^2+(m dot d)^2
                   <= 3*|m|^2*|d|^2.
```

Since |m|<=G+dG/2, replace 1+sqrt(3)/2 in DT_leg by sqrt(3)/2.
This improvement is rigorous for the real three-component jets here and
retains the scalar term unchanged.

Moreover, with the displayed Fourier F,G, both full and strip fields obey the
same F,G. One may also replace (2*F+dF)*dF by 2*F*dF and
(2*G+dG)*dG by 2*G*dG, including in the improved tensor bound. These
replacements follow from |L+L_K|<=2F and |m|<=G. They are optional; the
illustration below retains the original larger expressions.

### Sharper full-field estimates, if needed

Keeping both images gives U_pair=N/(4*pi)*sum_j a_j[(z-r_j)^-2+(z+r_j)^-2]
and V_pair=sqrt(2)*N/(2*pi)*sum_j a_j[(z-r_j)^-3+(z+r_j)^-3]. These
Fourier bounds also cover the strip fields.

For the full ideal field only, the Poisson kernel
P_h(Y)=h/(2*pi*(h^2+|Y|^2)^(3/2)) has

```text
||grad_(h,Y) P_h(Y)||_2
  = sqrt(|Y|^2+4*h^2)/(2*pi*(h^2+|Y|^2)^2) <= 1/(pi*h^3).
```

Convolution with nonnegative boundary mass <=1 therefore permits V=N*J3/pi,
removing sqrt(2) from the proposed full-field V. It can be used in the
original (2*G+dG) propagation, but does not by itself bound g_K by the same
sharper G. No such real-space refinement is needed for the conclusions here.

## Monotonicity and the uniform endpoint bound

For r in [0,R), z>=R, and p>=1, direct differentiation gives

```text
d/dz [sqrt(z)/(z +/- r)^p]
   = [+/-(r) - (2*p-1)*z]/[2*sqrt(z)*(z +/- r)^(p+1)] < 0.
```

The numerator is r-(2p-1)z for the plus image and -r-(2p-1)z for the
minus image. Both are strictly negative under r<R<=z. Thus the proposed
observation is valid for either image, including the potentially less obvious
plus image at p=1. Positivity of the atomic weights makes each corresponding
finite sum nonnegative and decreasing.

Specifically, sqrt(z)*e0, sqrt(z)*ex, and sqrt(z)*ey are positive sums of
these functions with p=1,1,2, respectively. The rescaling contribution
sqrt(z)*e0/(2*z)=dF/(2*z) also decreases. Therefore the three nonnegative
component majorants whose Euclidean norm defines dG all decrease, and so does
dG. Likewise F uses p=2; the derivative part of G uses p=3; and its remaining
part is F/(2*z). Both F and G decrease. This is an analytic proof on the
entire half-line, not an inference from samples.

For the depth-refined errors, the additional ratios D0(h)/B0 and D1(h)/B1
are positive decreasing functions of h=z+/-r; explicitly these are
exp(-h*K/sqrt(2))*ell^2*K/(ell^2*K+h/sqrt(2)) and
exp(-h*K/sqrt(2)). Thus the same componentwise monotonic proof applies.
The paired-image and real-space full-field improvements above also retain
monotonicity.

Products and sums of nonnegative decreasing functions decrease. Consequently
the displayed stress and square bounds, including the z^-2 scalar-stress
coefficient, attain their half-line supremum at R. W is independent of z.
The endpoint is finite because all frozen atoms lie strictly below R.
Together with the position-independent Fourier estimates this proves a
uniform bound over z>=R and (x,y) in R^2 for this omitted ideal strip.

## Cheap interval illustration at K=48

Read the stored atom arrays directly, without reconstructing a continuous
radial density or instantiating a Fourier evaluator. Use 60-decimal-digit
`MPIntervalContext` arithmetic, convert every stored float by its integer
ratio, use exact interval pi and square roots, and use the rational upper
endpoint of the inherited spatial-tail report's source64 mass. The stored
report hash and both array hashes matched the atomic review receipts:

```text
atomic report SHA256:
dd688eaa2bf21b98ef40e478f81fb11de4fe21d92ffcd862518fd4331b4d60b3
r array SHA256 (little-endian binary64):
61b5d63e46ae078a2fddf4a028eddc458c85ebb7b0ed6e26d61ffc8f83832b40
a array SHA256 (little-endian binary64):
f99e31f3862c4500f7bbdf48eeeddbb6c33a0a3ee76b6936a42df914d9e6b1a4
```

All 72 a_j were checked positive and all depths strictly between 0 and R.
W is approximately .06356570838083162752; B0<1.26665e-13 and
B1<6.07988e-12. Depth labels .4 and .8 below denote their exact binary64
values; 1 is exact. The entries are conservative decimal upper ceilings of
the evaluated interval majorants, converted with upward decimal rounding.
They are error bounds, not measured field errors or production results.

| z | F | G |
| --- | ---: | ---: |
| R=.4 | 2.05825 | 20.1735 |
| .8 | .623179 | 2.73165 |
| 1 | .435116 | 1.50693 |

The following table uses the original proposed F,G and tensor coefficient
1+sqrt(3)/2 throughout, so the improved stress algebra can further reduce it.
DT and DS already include W once; dF and dG are per-leg bounds.

| z | Strip bound | dF | dG | DT (source Frobenius) | DS (source scalar) |
| --- | --- | ---: | ---: | ---: | ---: |
| R=.4 | Proposed B0,B1 | 7.35331e-14 | 5.26329e-12 | 3.57328e-11 | 2.72112e-14 |
| .8 | Proposed B0,B1 | 5.11193e-14 | 3.55948e-12 | 3.26790e-12 | 5.72750e-15 |
| 1 | Proposed B0,B1 | 4.56390e-14 | 3.16142e-12 | 1.60062e-12 | 3.57033e-15 |
| R=.4 | Depth D0,D1 | 5.02843e-18 | 4.36950e-16 | 2.96486e-15 | 1.86078e-18 |
| .8 | Depth D0,D1 | 1.78282e-24 | 1.64521e-22 | 1.50978e-22 | 1.99750e-25 |
| 1 | Depth D0,D1 | 1.52128e-27 | 1.51530e-25 | 7.66847e-26 | 1.19009e-28 |

By the proof above, each R row is also a uniform all-depth/all-planar-location
bound for its chosen majorant. The improvement from depth damping is large
because atoms nearest R have very small weights; the sums preserve this fact.
This local calculation is review evidence, not a new serialized production
certificate or a comparison with the memory of a running process.

## Scope and recommended next control

A useful next evaluator control is a small, provenance-bound interval
calculation of the D0,D1 atom sums at R, followed by the physical-jet and
quadratic-source propagation above. It should identify the frozen atom arrays,
ell, K, original two-cap W, exact-N coefficient convention, and ideal q-domain,
and label the result as a uniform pointwise ideal k-strip omission bound.
This review implements no evaluator change and generates no report.

This controls only the difference between the full ideal transform and the
exact |k|<=K strip with q integrated over the whole real line. It does not
control finite q cutoff, cap-transition quadrature, Fourier momentum
discretization, rounded multipliers/exponentials/contractions, radial
continuum equivalence, or source-center quadrature. In particular
|fhat_y|<=1 is proved for the exact cap transform, not automatically for its
finite-quadrature approximation. Exact N*a_j/2 is not the distinct frozen
rounded coefficient target discussed in the atomic review.

Nor does the uniform pointwise bound give a finite continuum integral error
over an infinite exterior region: a constant bound in x,y cannot simply be
integrated over the plane. Response-kernel integrability, spatial decay,
finite-domain integration, and all other numerical errors require separate
control. No full exterior response, metric, collar, or entropy claim follows.

Implementation conventions were checked against
`scripts/holographic_bulk_exterior_fourier_ring.py` (multipliers, jets, source
weights), `scripts/holographic_bulk_continuum_collar.py` (cap transform and
reflection), and `scripts/holographic_bulk_heat_realspace.py` (stress_from_jet),
in addition to the atomic-tail review/results and stored certificate. These
were read only; the mathematical target remains the ideal one specified here.
