# Independent review of the opposite-cap mean quadrature

2026-10-24. **Accept the proposed construction as a finite-window numerical
diagnostic of the raw original mean $B(T_-,T_+)$. It is not a certified
value of the complete continuum pairing.** The qualified symmetric radial
form is taken as established. This review concerns its numerical use,
source labels, limiting procedure and error budget; it does not reopen
the radial theorem or authorize production.

Only this document is written. The source definitions, frozen preflight,
resolution diagnostic and existing implementation were inspected read
only. No source evaluation or integration was launched by this review.
Constants in the analytic estimates below have not been numerically
bounded. Reported residuals are diagnostics, not substitutes for those
constants.

**Target and coefficient.** Use the original real scalar, mass squared
−3/4, heat width ℓ=.16, normalized radial width ε=.04 with upper
support $R_c=.4$, original cap filter and compact center measure $J$.
The definitions are in [source_grid](../scripts/holographic_bulk_metric.py),
[cap_filter](../scripts/holographic_bulk_heat_preparation.py),
[CollarWeight](../scripts/holographic_bulk_collar_smear_transport.py), and
the [continuous preparation](../scripts/holographic_bulk_continuum_preparation.py).
No width, source normalization, cap or physical state changes in any of
the limits below.

Precisely, the ket centers are $b=(x_b,y_b)$, $y_b<0$, obtained from

```text
0<s<2, 0<phi<2pi,
zeta=exp(-s-.5+i phi),  x_b+i y_b=i(zeta-1)/(zeta+1),
Omega=2|zeta|/|1+zeta|^2,
dmu_-=Omega^3 exp[-s-1/s-1/(2-s)] ds dphi/(2pi).
```

The bra measure is its reflection $y_b\mapsto-y_b$, with the same
weights, not an additional factor two in either cap. The support obeys
$|b|\le S=\coth(.25)$ and $y_b\le-\tanh(.25)$ on the ket. Write

```text
f_b^-(X)=cap_filter(y,-1) H_ell(X-b),
f_b^+(x,y)=f_b^-(x,-y)  with the reflected center,
H_ell(X)=exp[-|X|^2/(2 ell^2)]/(2pi ell^2),
T_bc=mathcal T(f_b,f_c),
T_-=integral_cap- T_bb dmu_-(b),
T_+=integral_cap+ T_cc dmu_+(c).
```

Here $T_{bc}$ is the complete polarized conserved source, including
normal preparation. Its spatial part is the canonical scalar stress with
coefficient $c=-\sqrt2$, since $T^{prep}_{ij}=0$. Using only spatial
components in the already completed form retains the preparation through
the qualified conservation argument; it does not delete preparation from
the model.

The [Gaussian ledger](holographic_bulk_regulated_gaussian_ledger_20261024.md)
fixes the integrated mean as

```text
(1/2) integral dmu(b) dmu(c) B(T_bb,T_cc).
```

Its two ordered opposite-cap pieces are

```text
(1/2)[B(T_-,T_+)+B(T_+,T_-)] = Re B(T_-,T_+).
```

For the original real sources and real symmetric response this is exactly
$B(T_-,T_+)$: coefficient **one**, with no extra half, two or Wick
factor. The full mean also has ½$B(T_-,T_-)$ and ½$B(T_+,T_+)$.
The crossed graph instead integrates $B(T_{bc},T_{bc})$ with correlated
pair labels; separately averaging its legs would change it. The raw mean
here has all Euclidean vertex placements. It is not the selected modular
cap/fold placement, a QES surface term, a $C_2$/contact completion or an
entropy observable.

**What the finite-source basis preserves.** Source order8 means
8×16=128 ket centers. Retaining all128 real modes in
[source_modes](../scripts/holographic_bulk_source_modes.py) is an exact
orthogonal change of basis for that center quadrature in exact arithmetic.
If $j_b$ are its original weights, $V^TV=1$, and
$g_\alpha=\sum_b\sqrt{j_b}V_{b\alpha}f_b$, then linearity of every leg
operator gives

```text
sum_alpha mathcal T(g_alpha,g_alpha)
    = sum_b j_b mathcal T(f_b,f_b).
```

No eigenvalue division or additional eigenvalue weight is needed for these
unnormalized modes. Rotate the full two-dimensional source dictionary,
not its x and y factors separately. Small Gram eigenvalues do not imply
small relative arithmetic error in each rotated mode. All-mode retention
removes rank truncation as an error category; it does not remove center
quadrature, source-transform or floating-point errors. The mean is a sum
of quadratic stresses, not the stress of the averaged scalar leg, and the
weights must not be normalized into a probability measure.

**The actual finite functional.** Put $A_\pm=T_{\pm,ij}$,
κ=8πG (G=1 in the pilot), and
$\mathsf P A=I\operatorname{tr}A-A$. In two spatial dimensions
$\mathsf P$ is a self-adjoint Frobenius isometry. The
[qualified formula](holographic_bulk_radial_symmetric_form_20261024.md) is

```text
B = -kappa integral dz dt d2X K(z,t) conjugate(A_-(z)):P A_+(t)
    + C(Q_-,Q_+),                  K=min(z,t)/max(z,t),
Q_j=kappa integral_0^infinity z P A_j(z) dz,
C(U,V)=(1/(2kappa)) integral d2p/(2pi)^2
                         p^2 conjugate(Pi(p):Uhat) (Pi(p):Vhat),
Pi_ij=delta_ij-p_i p_j/p^2.
```

For the proposed diagnostic define $Z=4$, with the specified smooth
radial spatial mask χ=1 for r≤4, χ=0 for r≥6 and
χ=expit(1/t−1/(1−t)), t=(r−4)/2, between them. The exact
finite-window continuum functional being approximated is

```text
F_Z,chi = -kappa integral_0^Z dz integral_0^Z dt integral d2X
                         K(z,t) chi(X)^2 conjugate(A_-(z)):P A_+(t)
          + C(Q_-^Z,chi,Q_+^Z,chi),
Q_j^Z,chi = chi(X) kappa integral_0^Z z P A_j(z,X) dz.
```

The radial integrand has **χ²**, because each leg receives χ. The
boundary projection acts on the Fourier transform of **χQ⁺**. Spatial
projection does not commute with multiplication by χ; projecting an
uncut Q and subsequently multiplying by χ evaluates a different object.
The windowed tensors are numerical integrands, not a newly asserted
globally conserved source. No conservation-restoring stress, preparation
change or inverse on a periodic H3 is introduced.

The [initial protocol](holographic_bulk_mean_window_protocol_20261024.md)
uses radial panels [0,.04,.1,.2,.4,.8,1.6,3.2,4], orders8/12. Gauss nodes
avoid z=0 while approximating the interval starting at zero. Thus this
specific rule has no separate positive lower cutoff. Spatial reflection
is $A_+(x,y)=D A_-(x,-y)D$, $D=\mathrm{diag}(1,-1)$: xx and yy are
even under the tensor pullback, xy changes sign. This also applies to Q.
The Frobenius contraction counts xy twice.

**Current numerical evidence and rectangular followup.** The frozen
[preflight-v1](../data/derived/holographic-bulk-mean-preflight-v1/report.json)
has `all_pass=false`; its imaginary-leakage gate failed. At mesh1/16 the
inside stress discrepancies were .00454379/.00455951 for periods32/48,
while outside they were .000304204/.0000908006. Passing its point gate
did not make the whole preflight pass. No integrated value follows from
that report.

The separate
[resolution-v1](../data/derived/holographic-bulk-mean-resolution-v1/report.json)
has all five gates passing and 16 direct original-center point cases.
At $h_x=1/16,h_y=1/32$, inside discrepancies are .000113192/.000115398;
outside they are .000304204/.0000908006. Further y refinement leaves the
exterior errors essentially unchanged, while larger period reduces them.
This supports a frequency truncation contribution inside the collar and
a remaining box/sampling contribution outside. It is a diagnosis at those
points, not a uniform error bound or proof that all residuals are images.
The continuous-Fourier comparator itself has finite x/y cutoffs48/512,
panel orders12/16, cap order64 and radial-kernel order36.

The separately recorded Hermitian projection changes the whole Fourier
array by 2.22996e-16 relatively, lowers the maximum imaginary leakage to
1.09061e-16 and changes the two sampled stresses by at most3.74e-16.
This supports roundoff correction in a distinct new pack; it does not
retroactively pass the frozen failed pack. For paired lattice indices the
projection is ½[F(p)+conjugate(F(−p))]. Its absolute norm correction
is half the conjugacy defect. Global relative conjugacy and a weak
eight-mode block's relative leakage use different denominators; they
need not be numerically similar. Preserve all modes and the recorded
correction, rather than removing small modes to obtain a reality pass.

At this review's evidence cutoff, the rectangular implementation and
stricter1e-3 preflight are the parent's next step; no integrated run has
been reported. Required rectangular normalization is concrete:

| Quantity | Period32 | Period48 | Boundary padding64 |
| --- | --- | --- | --- |
| $N_x,N_y$ at $h_x=1/16,h_y=1/32$ | 512,1024 | 768,1536 | 1024,2048 |
| Cell measure | 1/512 | 1/512 | 1/512 |

The physical box remains square; the grid is rectangular. An inverse FFT
with its usual 1/(Nx Ny) normalization needs multiplier Nx Ny/L².
The forward approximation to a continuum Fourier transform needs hx hy.
Cropping [-6,6]² gives193×385 samples, and reflection reverses the y
index. These dimensions must not inherit the original square-array
assumptions. Nyquist scales are $K_x=16\pi\simeq50.27$,
$K_y=32\pi\simeq100.53$, with the explicitly dropped Nyquist lines
counted as part of frequency truncation. The scalar p=0 quadrature node
is retained; it is not the weighted p=0 boundary contribution, which is
zero. No scalar zero-mode deletion is justified.

**Local Fourier approximation and image bounds.** For an exact continuous
source transform, infinite uniform momentum sampling has the Poisson
interpretation

```text
(1/L^2) sum_n exp(i p_n.X) P(z,|p_n|) fhat_b(p_n)
       = sum_m q_b(z,X+Lm),    p_n=2pi n/L,
q_b=P(z,D)f_b,                 L_b=sqrt(z) q_b.
```

This equality concerns the full lattice, not the finite retained band.
Finite-band error is the omitted Fourier lattice sum, including dropped
lines; cap-transform quadrature and radial-kernel error are additional.
Sampling analytic x-Gaussian times `cap_transform` avoids introducing a
hard real-space crop of $f_b$. Do not replace it silently with a DFT of
a masked periodic Gaussian: multiplication by the nonperiodic cap mask
does not commute with periodizing the Gaussian.

The true radial profile permits useful conservative image estimates.
Write

```text
w(s)=exp(-s/epsilon) c(s)/(epsilon Z_w),  0<=s<=Rc,
c=1 for s<=Rc/2,
c=1-10u^3+15u^4-6u^5, u=2s/Rc-1, for Rc/2<s<Rc,
c=0 above Rc,   Z_w=integral_0^Rc exp(-s/epsilon)c(s) ds/epsilon.
tau(s)=-w'(s)>=0,
integral tau=w(0),             integral s tau(s) ds=1.
```

The source normalization in code is itself quadrature; its discrepancy
from this exact $Z_w$ belongs in the kernel/normalization error. It
does not authorize replacing the true w by an exponential without its
upper cutoff, a shifted wall or a delta profile.

With $N=\sqrt{2\pi}$, the exact inverse spatial transform of the
half-line Dirichlet kernel is

```text
G_z,s(X)=(1/(4pi))[(|X|^2+(z-s)^2)^(-1/2)
                  -(|X|^2+(z+s)^2)^(-1/2)],
q_b(z)=N integral_0^Rc tau(s) (G_z,s*f_b) ds.
```

It is positive. At distance r>0,

```text
0<=G_z,s(r)<=zs/(2pi r^3),
|partial_z G_z,s(r)|<=s/(pi r^3),
|grad_X G_z,s(r)|<=3zs/(2pi r^4).
```

For example, the first inequality follows by writing G as one half the
integral of the two-dimensional Poisson kernel
$a/[2\pi(a^2+r^2)^{3/2}]$ from |z−s| to z+s. The second follows
from the difference of $a/(a^2+r^2)^{3/2}$ at z±s and a bound on
its derivative. Thus a portion of f of mass $M_b$ separated from X
by d obeys

```text
|q_b|<=N z M_b/(2pi d^3),
|q_b,z|<=N M_b/(pi d^3),
|grad_X q_b|<=3N z M_b/(2pi d^4).
```

The actual capf is nonnegative and at most the normalized Gaussian, so
$M_b\le1$. Differentiating the separated kernels gives bounds
$C_m z d^{-3-m}$ for spatial derivatives of q and
$C'_m d^{-3-m}$ for those of q_z. Constants for the needed higher
derivatives must be bounded if these are to become a certificate.
These positivity bounds concern the original center legs. Rotated modes
can have either sign; apply linearity with absolute coefficients or bound
the original weighted center sums, rather than assuming positive modes.

The Gaussian is not compact. Keep its tails separate: for every center,

```text
integral_|Y-b|>a f_b(Y) d2Y <= exp[-a^2/(2ell^2)].
```

Use a smooth source split equal to one on |Y−b|≤a and zero above2a
only for estimating core and tail contributions. On the tail, sup norms
of finitely many derivatives are bounded by
$C_{m,a}(1+a)^{d_m}\exp[-a^2/(2\ell^2)]$, with the fixed cap-mask
derivatives included. The useful kernel operator bounds are

```text
||q[g](z)||infinity <= N min(z w(0),1) ||g||infinity,
||q_z[g](z)||infinity <= N w(0) ||g||infinity,
```

and their spatial-derivative versions, transferring derivatives to g.
The split leaves the original source intact; it is not an implementation
cutoff. If a future implementation actually truncates the Gaussian, its
omitted tail must be an explicit source approximation error.

For observations |X|≤R and an image m≠0 define
$d_m^0=L|m|-R-S$. Provided $d_m^0>0$, choose a=d_m⁰/4 in this
split. The core is at least d_m⁰/2 away, and the remaining term is
Gaussian-small in d_m⁰. Sum the core bounds and the separate Gaussian
remainders over m. Since ∑|m|⁻³ converges in two dimensions, for
fixed finite Z,R and large L this gives

```text
sup_(0<z<=Z, |X|<=R) |q_periodic-q|/z = O_Z,R(L^-3),
sup |q_periodic,z-q_z| = O_Z,R(L^-3),
sup |grad_X(q_periodic-q)|/z = O_Z,R(L^-4),
```

with analogous higher spatial derivatives and separate Gaussian tails.
For L32,R6 the nearest d_m⁰ is at least21.917, but inserting that
number alone is not a bound on the stress or response. Propagated fields
have algebraic tails even though their input heat functions have Gaussian
tails. Do not identify these two error mechanisms.

Stress is quadratic: periodizing its scalar legs produces cross terms
between images. It is not the periodization of the physical stress.
For a bilinear stress expression S and leg-jet error e, the relevant
bound has the form $C(2\|v\|\|e\|+\|e\|^2)$, not just an image
bound on S. Work with $q,q_z,\nabla q$ to preserve the z=0 factors.
In particular the canonical spatial stress is exactly

```text
A_ij=c [z q_i q_j
  -(delta_ij/2){z(q_z^2+|grad q|^2)+q q_z-q^2/(2z)}], c=-sqrt(2),
```

followed by the original weighted center sum. Derivatives of A needed
below require second spatial derivatives of q and spatial derivatives
of q_z. A pointwise comparison of A alone does not test those norms.

The cap-filtered source is uniformly Schwartz in X over the compact
center set, but its y transform is not a Gaussian multiplier after
multiplication by the cap mask. Arbitrarily high inverse-power Fourier
tail estimates are available with source-dependent constants; a bare
exp(−ℓ²q²/2) bound in y is not. This explains why fixed mesh and
fixed heat width are distinct controls. The original cap transition is
only1.959 grid cells wide at h=1/16, or3.919 cells at hy=1/32; these
counts describe resolution, not a convergence guarantee.
Likewise cap-transition order64 is a fixed numerical setting, not a
uniform transform-error bound as the retained momentum cutoff grows.
Any further bandwidth limit must control or refine that quadrature too.

**A usable functional error budget.** All plane norms below are over
ℝ² with Frobenius tensor norm, and $D(Q)=\|\nabla_XQ\|_2$.
The transverse contraction has norm at most one, hence

```text
|C(U,V)| <= D(U)D(V)/(2|kappa|).
```

For a comparison of A_j and A_j+δA_j, define

```text
M_j=integral ||A_j(z)||2 dz,    e_j=integral ||delta A_j(z)||2 dz,
d_j=D(Q_j),                   eta_j=D(delta Q_j).
```

Using K≤1, an absolute perturbation bound is

```text
|delta F| <= |kappa|(e_1 M_2+M_1 e_2+e_1 e_2)
          +(eta_1 d_2+d_1 eta_2+eta_1 eta_2)/(2|kappa|).       (1)
```

Use the fields/moments at each stage of a telescoping comparison in (1).
For numerical-field comparisons these A's are the windowed integrands,
extended by zero, so the norms never integrate a periodic continuation
over the whole plane.
For a finite window and a field/source error before multiplication by χ,

```text
eta_j <= |kappa| integral_0^Z z [||chi grad delta A_j||2
                                  +||grad chi delta A_j||2] dz. (2)
```

The derivative-of-window term cannot be discarded. Equations (1)–(2)
also show why small radial-order changes, pointwise relative errors or
small Gram-tail trace do not certify the completed response. Cancellation
between radial and boundary pieces can amplify relative error in their
sum. Keep absolute errors and both pieces separately.

A precise additive organization is

```text
|B_full-B_computed| <= E_radial_tail + E_spatial_window
                      + E_center + E_kernel_cap
                      + E_field_images + E_field_band
                      + E_integration + E_boundary_Fourier + E_roundoff.
```

Here center quadrature acts on the diagonal stress integrals, not on a
new averaged scalar source. Kernel/cap includes the radial profile's
normalization, P/P_z integration and cap-transform quadrature. Field-band
includes omitted Nyquist lines. Integration includes radial quadrature,
plane quadrature and moment formation. Boundary-Fourier compares the
Fourier sum to the continuum boundary integral of the **same finite Q
approximant**. Each preceding error changes both radial and boundary
pieces through (1); its Q derivative error is not to be added a second
time as an independent uncertainty. These are deterministic triangle
bounds, not independent statistical errors to add in quadrature.

The source-order quadrature converges on smooth center-dependent jets
and their required spatial derivatives over a fixed observation window.
A derivative-norm quadrature estimate, or a separately labelled
source-order diagnostic, is appropriate. Convergence in total variation
between a continuous measure and its atomic quadrature is not: those
measures remain mutually singular. All128 modes therefore certify only
the finite-center algebra.

**Explicit radial omissions.** The established source estimates supply
constants $c_{0j},c_{\infty j},d_{0j},d_{\infty j}$ such that

```text
a_j(z)=||A_j(z)||2 <= c_0j z near zero, <= c_infj z^-4 for large z,
||grad A_j(z)||2 <= d_0j z near zero, <= d_infj z^-5 for large z.
```

Let $H_j=\int_0^\infty a_j(t)dt/t$ and
$N_j=\int_0^\infty t a_j(t)dt$, both finite. If a positive lower
cutoff a is used, the omitted radial-volume term is bounded by

```text
E_volume,low <= |kappa| a^3 (c_01 H_2+c_02 H_1)/3,
E_volume,high <= |kappa| Z^-4 (c_inf1 N_2+c_inf2 N_1)/4.       (3)
```

These follow from K(z,t)≤z/t and K(z,t)≤t/z, respectively, and a
union bound for the two omitted legs; they include mixed retained/tail
regions. For the full unwindowed moment,

```text
||delta Q_j||2 <= |kappa|[c_0j a^3/3+c_infj/(2 Z^2)],
D(delta Q_j) <= |kappa|[d_0j a^3/3+d_infj/(3 Z^3)].            (4)
```

Insert (4) into the boundary part of (1). Thus the displayed conservative
large-Z rates are Z⁻⁴ for the radial volume and Z⁻³ for boundary
cross error, not an exponential radial tail. Constants and the threshold
where the exterior bounds hold remain to be evaluated. If comparing
already-windowed moments, the bound additionally contains
$\|\nabla\chi\|_\infty\|\delta Q\|_2$, potentially of order
Z⁻² times that window-gradient constant. No Z⁻³ rate for this
particular comparison may be asserted without controlling that term.

For the current rule a=0, the low-cutoff terms in (3)–(4) are absent;
quadrature error on the first panel remains. The accepted estimates
$A=O(z)$, $q=O(z)$ and smooth q/z justify finite endpoint integrals.
They do not justify losing small-z cancellations in floating arithmetic.

**Spatial exhaustion and Q's boundary derivative norm.** Write
$Q^Z=\kappa\int_0^Zz\mathsf P A\,dz$. For the current window,

```text
D(Q^Z-chi Q^Z)
 <= ||1_{r>4} grad Q^Z||2 + ||grad chi Q^Z||2.               (5)
```

The second term is confined to4<r<6. It measures a real boundary-form
effect of the spatial cutoff, not a dispensable numerical artifact. Its
bound involves Q itself as well as its derivative. The radial-volume
spatial omission is exactly the integral with factor1−χ², bounded by

```text
|kappa| integral_0^Z dz dt K(z,t)
          ||1_{r>4} A_1(z)||2 ||1_{r>4} A_2(t)||2.           (6)
```

For a growing family χλ(X)=χ(X/λ), replace4/6 by4λ/6λ and
use ∥∇χλ∥∞=λ⁻¹∥∇χ∥∞. At fixed finite Z the
separated-kernel bounds above give, sufficiently far from the centers,

```text
|A_j(z,X)| <= C_Z z r^-6,
|grad A_j(z,X)| <= C'_Z z r^-7,    0<z<=Z,
```

plus Gaussian remainders, uniformly after the finite center integral.
Consequently tail L2 norms scale at worst as r⁻⁵ and r⁻⁶. Formula
(6) then gives O_Z(λ⁻¹⁰) for the radial spatial omission and (5)
gives O_Z(λ⁻⁶) for the Q derivative omission. These are conservative
fixed-Z asymptotic rates with unevaluated source-dependent constants.
They are not numerical error bars at inner radius4, and their constants
must not be held fixed while sending Z to infinity. General H1 exhaustion
also proves convergence without using a rate.

**Boundary Fourier quadrature is a separate limit.** For a fixed sampled
χQ⁺, pad zeros to periods32,48,64 without recomputing the scalar fields
or changing the mask. For each scalar period and radial order this gives
an independent boundary-period comparison. With rectangular mesh,

```text
Qhat_disc(p)=hx hy sum_X exp(-ip.X) Q_chi^Z(X),
C_disc=(1/(2kappa L_boundary^2)) sum_p p^2
           conjugate(Pi:Qhat_-) (Pi:Qhat_+).
```

For physical periods Lx,Ly unequal, replace L² by Lx Ly. The contraction
is $(p_y^2 Q_{xx}-2p_xp_y Q_{xy}+p_x^2 Q_{yy})/p^2$, followed by
the p² weight. The weighted zero entry is zero. There is no independent
continuum delta mode or singular infrared counterterm to insert.

Compact support of Q inside the padding does not make the Fourier
boundary form exact on any torus: the transverse operator is nonlocal.
Padding decreases momentum spacing but does not raise the Nyquist
cutoff or repair aliasing of Q. Quadratic stress can contain twice the
scalar bandwidth, and multiplication by χ adds further frequencies.
Thus the boundary padding test must eventually be supplemented by mesh
or integration/dealiasing refinement, not read as a complete boundary
error bound.

Two useful continuum estimates show the relevant norms. For δ>0,

```text
|C restricted to |p|<delta|
 <= delta^4 ||Q_1||1 ||Q_2||1/(16pi |kappa|).
```

This bounds a small disk, including the cell around zero; it is not the
total Fourier quadrature error. Away from zero, the symbol and transforms
are smooth and ordinary quadrature derivative bounds apply. At high
momentum, if Q_j is in homogeneous H^(1+s), s>0,

```text
|C restricted to |p|>K|
 <= K^(-2s) ||Q_1||dotH^(1+s) ||Q_2||dotH^(1+s)/(2|kappa|).
```

For a rectangular retained band use the smaller coordinate cutoff to
bound its complement conservatively. Aliasing and quadrature errors
require their own bounds; a tail estimate on an exact transform does not
bound a DFT's aliased coefficients. None of these norms was measured by
the two stress-point comparisons.

**Defensible continuum limits and quadrature order.** One safe iterated
construction is:

1. Fix finite Z and a smooth compact spatial mask. Converge center
   quadrature, cap-transform and radial-kernel integration. For field
   quadrature, increase L with mesh held fixed to diagnose sampling and
   images, then refine both mesh spacings to remove the remaining finite
   band. Equivalently take a diagonal sequence with separate errors
   controlled. L increasing at fixed N is not this test.
2. Converge radial and plane integration of these local fields, and
   converge the boundary Fourier integral of the same finite moment.
   For the latter increase padding at fixed mesh, then refine the mesh.
   Only these inner limits define the continuum F_Z,chi for the original
   center measure. Two boxes, two orders and three paddings are probes of
   these limits, not their completion.
3. Exhaust spatial windows at fixed Z, then send Z to infinity using
   (3)–(5). A lower cutoff, if introduced for a future method, also goes
   to zero. Joint limits require quantitative uniform versions of the
   displayed error bounds. The heat, cap and radial-source parameters
   stay fixed throughout.

At fixed mesh, L→∞ approaches a band-restricted quadrature problem,
not yet the physical continuum. At fixed L, extending a periodic field
to arbitrarily large z is expressly excluded: its discrete scalar zero
mode has the [known nonphysical global tail](holographic_bulk_periodic_scalar_ir_results_20261015.md).
All Poisson comparisons here are on fixed $z\le Z,|X|\le R$. In
particular a Z-refinement requires its own local Fourier accuracy check;
the previous fixed-window image estimate is not automatically uniform
when Z grows with L.

The cumulative radial algorithm evaluates the discrete min/max matrix
exactly up to arithmetic, including the diagonal once. It does not make
the discretization error exponentially small. K has a first-derivative
cusp at z=t. Even for smooth amplitudes away from zero, fixed-order
tensor-product panel quadrature has diagonal-cell errors of order h³
each, normally accumulating to O(h²); increasing Gauss order alone
does not justify a smooth-integrand high-order remainder. A triangle-split
rule or a separately derived cusp correction could support stronger
claims. Near zero use the actual A=O(z) cancellation, and split the
radial-profile joins at.2 and.4 as already planned. Its zero extension
is C2, not assumed infinitely radially differentiable. The order8/12
comparison therefore remains an empirical quadrature diagnostic.

The immediate small-grid/basis and point benchmarks are appropriate
feasibility evidence. A subsequent passed rectangular preflight would
qualify only that stated finite diagnostic. Preserve the failed v1,
the distinct frequency/reality diagnosis, the source/radial/mesh/padding
labels, and separate radial, boundary, completed and deliberately
omitted-boundary values. Until the missing norms and tails are bounded,
the defensible label remains **raw opposite-cap mean, finite source and
finite window diagnostic; full continuum error not certified**.
