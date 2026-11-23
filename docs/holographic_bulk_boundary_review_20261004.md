# Independent Weak Boundary and Radial Flux Review

October 4, 2026. Bounded analytic sidecar; this is the sole written file.
The global review is frozen and has not been edited. No parent numerical
implementation, tensor-coefficient reconstruction, report, or test suite
was run. No additional agent was used.

## Result and Exact Scope

For the specified complete corrected Landau TT kernel, the weak boundary
limit in equation (23) of the [global review](holographic_bulk_global_review_20261004.md)
holds on compact smooth boundary tests, including tests crossing the
limiting null cone. The mixed radial component vanishes weakly at a
controlled rate. For a fixed interior observation X and sufficiently
small source depth z, the estimates proved below are

```text
C_X,zz/z = (2/pi) H_X[c_f(X;b)] + O_D'(z(1+|log z|)),
C_X,zi = O_D'(z(1+|log z|)).                                 (1)
```

The meaning of O_D' is a uniform finite-order distribution seminorm,
not separated pointwise falloff. Order 16 suffices for the estimates
below; no optimal order is claimed. The proof keeps the full residual
after subtracting the scalar Hodge contribution and controls the region
where the direct and reflected null surfaces merge as z tends to zero.

For the EXACT advanced scalar Poisson solution q_A of the global review,
compact smooth external smearing gives a uniform smooth boundary
expansion with its derivatives. Combining it with (1) proves that the
SIGNED radial remainder (24) tends to zero, with an upper bound
`C_j z(1+|log z|)`. This closes that local weak-boundary gate in its
stated causal-distribution prescription. It does not evaluate the full
cap/fold, replace the vertex region, or remove its other faces.

There is an important negative result as well. Compact smearing does
NOT make every interchange with a finite-width contour legitimate.
Integrating a finite-imaginary-width scalar discontinuity over a sharp
one-sided time interval, then taking z to zero, loses its leading
advanced endpoint contact. That family does not obey the uniform scalar
expansion used here. The obstruction and its precise limit are given
below; the contour endpoint jets cannot be discarded.

The parent's Fourier-Laplace computation over `u>0, all Y` is a
full-Poincare-future radial-flux control. That region is not the original
Rindler wedge vertex region. The theorem localizes on smooth boundary
patches; neither the theorem nor the mode control completes the selected
Rindler placement or substitutes for the actual prepared state.

## Inputs, Ordering, and the Mixed-Index Sign

Read the current [research state](RESEARCH_STATE.md), the frozen global
review, the [inverse review](holographic_bulk_inverse_projector_review_20261004.md),
the [inverse argument](holographic_bulk_inverse_argument_20261004.md), and
the [global kernel argument](holographic_bulk_global_argument_20261004.md).
The inverse review identifies the scalar Hodge piece and the remaining
even/logarithmic modes. The global argument supplies the already checked
raw-basis reconstruction and its continued branches. This audit derives
distribution bounds from those inputs; it does not reconstruct their
polynomials. The underlying covariant projector construction is in
[D'Hoker et al., section 5](https://arxiv.org/html/hep-th/9902042).

Use the Poincare metric

```text
ds^2=z^-2(dz^2-du^2+dY^2), eta_ij=diag(-1,+1),
X=(t_X=0,a,Y_X=0), a>0,
D=a^2+Y^2-u^2, Z=(D+z^2)/(2az), 0<z<a/4.
```

Observation tensor indices are suppressed. C is the discontinuity of
G2 without `32pi G`, with observation first and all tensor Wick factors
included. Since X is earlier than the source for u>0, its scalar ordering
is the negative of the positive-time direct/reflected discontinuity.
For example `c_f(X;b)=-pi a^3 delta''(D)` on this positive-time boundary
patch. Both complex banks are estimated below; the physical ordering
is imposed consistently afterwards.

All source indices in the following expressions are COVARIANT. The
unsigned coordinate integrand of the radial flux is

```text
B_z[j] = integral_(u>0) du dY
   z [C_X,zz partial_z q_A + eta^ij C_X,zi partial_j q_A]
 = integral z [C_X,zz q_A,z - C_X,zt q_A,t + C_X,zY q_A,Y].    (2)
```

The outward lower-radial-boundary flux is `-B_z`. Thus the corrected
unambiguous reading of the global review's (22)-(24) is

```text
R_z[j]=H_X[q](X)-B_z[j],
q(X)=integral db j(b)c_f(X;b).                               (3)
```

Its earlier plus-sign notation for the contracted i index requires
Lorentz raising. Reading that index as a Euclidean covariant sum is
incorrect. This clarification is recorded here without editing the
frozen review.

## Scalar Hodge Piece and the Residual

In the collar `z<a/4`, the source is separated from the observation
coincidence locus. There the exact analytic decomposition is

```text
G2 = S + E,
S=(1/2) H_X H_y G3,
G3(Z)=1/[4pi w(Z)(Z+w(Z))^2],
w(Z)=sqrt(Z-1)sqrt(Z+1), w(Z)~Z at infinity.                 (4)
```

G3 is the positive Euclidean inverse of `-Box+3`, continued on the
specified banks. This is an auxiliary scalar part of the covariant
projector construction, not an additional physical graviton mode.
Possible coincidence-supported terms do not meet this collar.
Lorentzian null singularities of S and E are retained as analytic
boundary values. Splitting them here does not authorize separately
integrating their stronger coincidence singularities elsewhere.

Let g_E denote the invariant generating function for E, and f_E its
normal-tangential coefficient in the notation of the inverse review.
On BOTH required large-Z half-plane branches,

```text
g_E=O(Z^-4(1+log Z)),
partial_Z^k g_E=O(Z^-4-k(1+log Z)), k=1,2,
f_E=O(Z^-3(1+log Z)),
purely tangential geodesic coefficients=O(Z^-2(1+log Z)).      (5)
```

These are uniform complex-sector estimates, not just real Euclidean
asymptotics. To see their continuation domain, use
`w=Z(1+O(Z^-2))` and `r=log(Z+w)=log(2Z)+O(Z^-2)` for `|Z|>2`.
The fastest combination cancels the Z^-2 generating branch; subtracting
(4) removes the odd Z^-3 branch. The remaining even/log series converges
as a regular-singular expansion in 1/Z, with the indicated differentiated
bounds. The logarithm on the negative real banks differs by its fixed
imaginary constant; it does not regenerate a slower power. No additional
modular winding or principal-branch reset is included in (5).

## Uniform Control of the Merging Null Surfaces

The two bulk null surfaces are `D=-z^2+2az` and `D=-z^2-2az`. They both
approach D=0. On compact boundary sets meeting that cone, u is bounded
away from zero, since `u^2=a^2+Y^2` there. Hence `(D,Y)` is a regular
coordinate system and its Jacobian and fixed derivatives are bounded.
Away from this cone the ordinary analytic estimates already suffice.

Complexify D to `d=D+i delta`, with delta>0, and similarly for the
lower bank. Write `h=|d|`. Coefficients containing u are evaluated with
the local holomorphic root `u=sqrt(a^2+Y^2-d)`. This gives the same
boundary distribution as the physical imaginary-time prescription;
its imaginary normal is nonzero on the cone. Constants below are
uniform on a fixed slightly enlarged compact patch.

### Outer Region: h Greater Than a Fixed Multiple of z

Use source unit coordinate directions `e_z=z partial_z`,
`e_i=z partial_i`, and the analytic unit geodesic direction n'. Direct
differentiation gives

```text
n'.e_z=(z/a-Z)/w,
n'.e_i=(partial_i D)/(2a w),
e_z=(n'.e_z)n'+v,
v=O(z/h) in source unit-coordinate components.               (6)
```

These are component estimates, not positivity arguments with a
Lorentzian norm. The normal component of v is smaller, O(z^2/h^2).
For instance
`1-(n'.e_z)^2=(D-a^2)/[a^2(Z^2-1)]` is an exact algebraic check.

In a fixed observation frame, n and parallel transports of source unit
coordinate vectors are `O(1/h)` on this region. The radial cancellation
can be seen without estimating two large terms separately. If
`p_m=partial_Xm Z=A_m/z+z B_m`, then exactly

```text
P_m,e_z=-z partial_z p_m+p_m(z/a-Z)/(1+Z)
       =p_m(1+z/a)/(1+Z)-2z B_m.                            (7)
```

For tangential vectors the analogous expression is
`P_m,e_i=-z partial_i p_m+p_m z partial_i Z/(1+Z)`.
Both have the claimed bound; transport of v is `O(z/h^2)`.
Combining (5)-(7) with the exact geodesic normal-normal and
normal-tangential identities of the inverse review gives

```text
|E_X,zz| <= C z^2 h^-6 [1+|log z|+|log h|],
|E_X,zi| <= C z   h^-5 [1+|log z|+|log h|].                  (8)
```

For example the three contributions to E_zz, before converting its
source indices back to coordinates, have orders
`g_E h^-2`, `f_E z h^-3`, and `Z^-2 z^2 h^-4`.
Each is bounded by `C z^4 h^-6` times the logarithm. The two source
coordinate indices divide by z^2. For E_zi only one small tangential
projection from (6) is needed; its leading bound is the second line
of (8). This is why bounding each raw tensor term separately at large
Z would be too crude.

The scalar branch in (4) has

```text
G3=z^3 f_X(d)/(2pi)+O(z^5), f_X(d)=a^3/d^3,
H_y,zz=partial_z^2+z^-1 partial_z-z^-2,
H_y,zi=partial_i(partial_z+z^-1).
```

With coefficients and remainders retained as holomorphic functions,
this implies on the same outer region

```text
S_X,zz=(2/pi)z H_X[f_X]+R^S_zz,
|R^S_zz|<=C z^3 h^-7,
|S_X,zi|<=C z^2 h^-6.                                      (9)
```

The two normalization checks are `H_y,zz z^3=8z` and
`H_y,zi(z^3 f)=4z^2 partial_i f`. The shift d+z^2 in Z is included
in R^S_zz; it is not discarded before estimating the remainder.

### Inner Region: h of Order z or Smaller

Here the large-Z expansion is NOT used. On a bounded complex Z set,
the existing raw-basis coefficients are polynomials multiplying g and
its first two invariant derivatives. For S and E their endpoint
singularities are at worst order 9/2; the looser integer bound 5 is
sufficient. There are no parallel-transport denominators to estimate
separately in this raw basis.

At fixed compact source/observation coordinates,
`p=O(z^-1)`, `q_z,q_i=O(z^-1)` in this inner region,
`M_mz=O(z^-2)`, and `M_mi=O(z^-1)`.
Thus every required raw component of S or E is bounded by

```text
C z^-4 (z/delta)^5 = C z delta^-5,   delta<=C0 z.            (10)
```

The subtracted scalar leading term in (9) also has bound
`C z delta^-5`. Since delta<=C0 z, these inner bounds imply, with a
deliberately generous common exponent 12, the following UNIFORM
estimates on both inner and outer regions:

```text
|E_X,zz| <= C z^2(1+|log z|) delta^-12,
|E_X,zi| <= C z  (1+|log z|) delta^-12,
|R^S_zz| <= C z^3 delta^-12,
|S_X,zi| <= C z^2 delta^-12.                                (11)
```

For example `z delta^-5 <= C z^3 delta^-12` in the inner region
because `delta^7/z^2 <= C z^5`. On the outer region use h>=delta
in (8)-(9), absorbing a logarithm of h into an additional inverse
power. All estimates hold for z in a fixed bounded collar. This step
explicitly controls the coalescing direct/reflected surfaces which a
separated Euclidean falloff argument leaves untreated.

## From Holomorphic Bounds to Distribution Seminorms

The elementary boundary-value estimate used here is as follows. If a
family F_z is holomorphic above a real interval and
`|F_z(d+i delta)|<=A(z) delta^-N` on a slightly enlarged strip, its
boundary values satisfy

```text
|<F_z^+,phi>| <= C A(z) ||phi||_(C^(N+2)),                   (12)
```

for tests supported in the smaller interval. One proof extends phi
almost analytically through order N+1, so its antiholomorphic derivative
is bounded by `C delta^(N+1)||phi||_(C^(N+2))`, then uses the
Cauchy-Green identity. The strip integral is absolutely bounded by
`A(z) integral delta d delta`; the upper edge is bounded as well.
This constructs the boundary value and gives its finite-order estimate.
Applying the same argument to F_z shifted by a nonnegative imaginary
height makes the bound uniform in that regularization. The lower bank
has the identical estimate.

Apply (12) to (11), pull back through `(u,Y)->(D,Y)`, and use a finite
partition of unity. Taking order 16 leaves room for the coordinate
Jacobians and cutoffs. The result is, for each compact K,

```text
|<C_X,zz-(2/pi)z H_X[c_f],phi>|
 <= C_K z^2(1+|log z|) ||phi||_(C^16),
|<C_X,zi,phi>| <= C_K z(1+|log z|) ||phi||_(C^16).             (13)
```

This proves (1). In particular the normalized radial component and its
limiting boundary-value distribution may be tested against a uniformly
bounded family of smooth tests depending on z. The tensor boundary
limit itself commutes with approaching the causal bank in this weak
topology: the bounds on the normalized error are uniform in the
imaginary displacement, and the leading boundary kernel has its own
unique distributional boundary value. No uncontrolled interchange of
two separately singular pointwise kernels is used.

## The Advanced Scalar: Smooth Expansion and High Frequencies

Let `j in C_c^infinity((s0,s1) x R)`, `0<s0<s1`, and use the advanced
q_A defined in the global review. Fix sigma>0 and write

```text
j(s,Y)=e^(-sigma s) integral d omega dk/(2pi)^2
          exp(i omega s+i kY) jhat_sigma(omega,k),
p=sigma-i omega, lambda=sqrt(p^2+k^2), Re(lambda)>0.
```

The exact advanced Poisson multiplier is

```text
q_A[exp(-ps+ikY)](u,z,Y)=-Q(z;p,k) exp(-pu+ikY),
Q=(pi/4) z lambda^2 K2(lambda z).                            (14)
```

On the whole Laplace line, `Re(lambda)>=sigma` and
`|lambda|<=C_sigma(1+|omega|+|k|)`. The first inequality follows by
squaring the expression for Re sqrt(p^2+k^2); the difference of the
two required squared quantities is `4 sigma^2 k^2>=0`.
Thus the root stays on the prescribed bank, even near a large-frequency
boundary light cone.

For small w in the closed right half-plane,
`K2(w)=2/w^2-1/2+O(w^2(1+|log w|))`, with its differentiated
expansion. For large w there, K2 and its derivative are bounded by
`C |w|^-1/2 exp(-Re w)`. These facts follow from the integer-order
[power series](https://dlmf.nist.gov/10.31) and the uniform complex
[large-argument expansion](https://dlmf.nist.gov/10.40).
Split frequencies at `z|lambda|=1`. In the lower region the small-w
remainder applies. In the upper region its proposed bound
`z^3 |lambda|^4` dominates Q and both subtracted leading terms;
`z^2 |lambda|^4` dominates their z derivatives. This controls frequencies
of order 1/z and larger rather than Taylor expanding at fixed frequency.

Define the finite Schwartz seminorm

```text
S_m(j)=integral d omega dk
 (1+|omega|+|k|)^m |jhat_sigma(omega,k)|.
```

Since the Fourier transform is rapidly decreasing, the split estimates
give on any fixed compact set of (u,Y), for every integer m>=0,

```text
D_b=partial_u^2-partial_Y^2,
q_A=-pi j/(2z)+(pi z/8)D_b j+r_z,
||r_z||_(C^m) <= C_m z^3(1+|log z|) S_(m+6)(j),
||partial_z r_z||_(C^m)
 <= C_m z^2(1+|log z|) S_(m+6)(j).                          (15)
```

Tangential derivatives are included in these bounds. In particular

```text
(2z^2/pi) partial_z q_A=j+O_(C^m)(z^2),
z partial_i q_A=-(pi/2)partial_i j+O_(C^m)(z^2).             (16)
```

The constants in (16) are controlled by the indicated higher seminorms
of j, not by pointwise source values. Finite propagation gives a fixed
compact support for q_A on `0<=u<=s1`: if the source lies in `|Y|<=M`,
then `|Y|<=M+s1` suffices, and q_A vanishes for u>s1. On a boundary
collar the causal tensor has no support near u=0, because
`u^2-Y^2 >= (a-z)^2`. A smooth cutoff below, say, a/2 removes that
irrelevant corner for all small z. We can therefore use the functions
in (16) as fixed-compact-support test families in (13).

## The Radial Remainder Vanishes in This Prescription

Put `T_z=C_X,zz/z`, `T_0=(2/pi)H_X[c_f]`,
`f_z=(2z^2/pi)partial_z q_A`, and
`h_z^i=z eta^ij partial_j q_A`. Equations (13) and (16) give

```text
B_z=(pi/2)<T_z,f_z>+sum_i <C_X,zi,h_z^i>,
f_z=j+O_(C^16)(z^2),
h_z^i=-(pi/2)eta^ij partial_j j+O_(C^16)(z^2).
```

The first term tends to `H_X[q]`. The mixed term tends to zero by its
own uniform seminorm estimate; it has not been omitted for pointwise
smallness. More quantitatively, with ample derivative room,

```text
|R_z[j]| <= C z(1+|log z|) S_32(j),
lim_(z->0) R_z[j]=0.                                       (17)
```

This proves the requested compact-test weak-boundary statement and the
radial remainder limit. Constants depend on the fixed observation,
source domain, chart, and sigma; they are not numerical error bars.
The upper bound allows an O(z) sequence in particular. It is not a
uniform infinite-boost or observation-to-boundary estimate.

Multiplying the flux test by a smooth cutoff supported inside a
Rindler-boundary patch preserves the proof. One must still transform
the source and metric weights consistently. A sharp subregion edge is
not one of these smooth tests and carries its own face/corner data.
Summing local radial identities therefore does not erase the original
Rindler horizon, time, transverse, or cap faces. The exact selected-fold
identity still includes its projector source Q=L A and the improved
Einstein current, as in the frozen global review.

## What the Laplace-Fourier Controls Can Establish

The parent uses real p>0 and real k with the exact q_A in (14). Such a
mode is not compact and is not the prepared state. Its time-future
Poincare integral is also not the original Rindler vertex region.
Real-p numerical agreement alone would not establish density in the
compact test class.

There is, however, analytic polynomial control on the full vertical
Laplace line needed for that density argument. For the SHARP causal
kernel its support has `|Y|<=u+O(1)` and u bounded away from zero in
the collar. In the proof of (13), allowing u,Y to grow only makes
constants polynomial: p,q,M are polynomial in those coordinates times
fixed radial factors, the near-cone Jacobian is 1/(2u), and the far-Z
branches have algebraic/logarithmic growth or decay. Covering the cone
by unit patches therefore gives bounds growing as a finite power of
`1+u+|Y|`. There is no exponentially growing branch on these banks.

Insert a smooth cutoff equal to one near the causal support. All its
derivatives can be chosen polynomially bounded. On that support,
`exp(-sigma u)` dominates every such polynomial. The distribution order
in (13) contributes at most 16 powers of p,k; the Poisson multiplier
and its subtracted expansion require at most six more. A conservative
bound for this full-Poincare-future radial remainder is consequently

```text
|R_z(p,k)| <= C_(a,sigma) z(1+|log z|)
                          (1+|omega|+|k|)^32,
p=sigma-i omega.                                           (18)
```

Spatial/time exhaustions converge uniformly with polynomial times
`exp(-sigma R)` tails. This statement uses the causal boundary values
and exact Poisson q_A, not an arbitrary finite-width contour surrogate.
It proves that Fourier inversion against the Schwartz function
jhat_sigma is legitimate and reproduces (17). Thus the compact-test
result is supported by analytic bounds independently of the mode runs.
Neither (18) nor those runs identify the full Poincare vertex region
with the Rindler one.

## A Precise Noncommuting-Regulator Obstruction

Let c_eta be the difference of the two smooth scalar kernels at relative
times shifted by plus/minus i eta. Consider the otherwise tempting
replacement

```text
qtilde_A,eta(u,z,Y)=integral_(s>u) ds dYb j(s,Yb)c_eta(u,z,Y;s,Yb).
```

For fixed eta>0 the shifted denominators are bounded away from their
real null singularities on each compact integration region. The explicit
scalar prefactor then gives

```text
qtilde_A,eta=O_eta(z^3),
partial_z qtilde_A,eta=O_eta(z^2),
partial_i qtilde_A,eta=O_eta(z^3).                           (19)
```

In particular `z qtilde_A,eta -> 0` at fixed eta, whereas the exact
advanced boundary value has `z q_A -> -pi j/2`. Smooth compact j does
not cure this difference. At fixed eta the corresponding radial tensor
kernel has `C_eta,zz=O_eta(z)` and `C_eta,zi=O_eta(z log z)` on compact
sets. Its radial product with (19), even localized to a compact patch,
tends to zero instead of the corresponding generally nonzero limiting
boundary pairing. A test with suitable derivatives on D=0
makes that discrepancy explicit through `c_f=-pi a^3 delta''(D)`.

This is a failure of uniform scalar endpoint data, not of the tensor
estimate (13). At finite eta, differentiating the one-sided time
integral produces endpoint jets; a full contour also has the associated
join terms. Keeping those terms, or using the exact Poisson q_A as in
the parent control, preserves the contact. Dropping them and claiming
an arbitrary joint or reversed limit is refuted by (19). No ratio
eta/z or missing contact coefficient has been fitted in this review.

## Verification and Remaining Ledger

Independent in-memory exact checks passed for (6)-(7), the Hodge radial
factors 8 and 4, the scalar normalization
`lim_(Z->infinity) Z^3 G3=1/(16pi)`, the first two Poisson coefficients,
and the square-root inequality underlying Re(lambda)>=sigma. These
checks imported no parent modules. Direct symbolic expansion of K2
initially omitted its constant term and returned a spurious divergent
limit. Rewriting it by the exact recurrence `K2=K0+2K1/w` gave
`Q=pi/(2z)-pi z lambda^2/8+O(z^3 log z)` and passed the check; no target
or physical formula changed.

The parent reports retaining a failed whole-reflected-halfline spectral
interpolation and earlier extended-grid precision failures. Splitting
the reflected endpoint interval from its regular tail, then using exact
rapidity moments and high-precision quadrature, reportedly gives
degree 24-to-36 changes around `1e-8` and trace residuals around `1e-28`.
Reported target errors at z=.25,.125,.0625 are
`.139152893,.067984257,.033717192` for p=1,k=0 and
`.139354737,.067798158,.033574557` for k=.4; a subsequent smaller-depth
update reports errors below .009. These are parent-reported mode
controls, not independently rerun numbers or a proof inferred from a
fit. They are compatible with (17)-(18). The pre-existing 511-test,
28-gate milestone was read as context and not rerun by this audit.

The parent subsequently reports a different-method check: the complete
Euclidean Poincare kernel's two-dimensional Fourier flux, using angular
`2pi J0` moments and the stated external Wick rotation, agrees with its
Lorentzian finite-part mode flux to about `1e-8` at z=.25,.0625 and
k=0,.4. That route avoids null finite parts in the Euclidean integral.
It is separate numerical evidence for the finite-cutoff mode control;
it is not a premise of (11)-(18), a compact-test proof by itself, or an
identification of the Poincare and Rindler vertex regions. All earlier
reported numerical failures remain retained.

The new accepted result is the weak radial boundary mechanism with its
mixed-index sign, compact smearing, and exact advanced endpoint data.
The nonzero isolated J, projector/constraint source, all region-labelled
faces, counterterm and corner currents, matter and state/reference
variations, HW charge translation, other diagrams, infinite modular
endpieces, independent feasibility, and unfitted total comparison remain
in the ledger. No homogeneous Einstein-mode representation, selected
Rindler-region completion, full-order-G result, or new-physics claim
follows from this bounded review.

Bounded review finalized with the analytic result (17) and the explicit
regulator obstruction (19). The frozen global review and parent files
were not changed.
