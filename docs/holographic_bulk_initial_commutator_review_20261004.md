# Initial Constraint Commutator: Independent Review

October 4, 2026. Completed bounded internal AI mathematical review, not
external peer review. Only this new sidecar is written. No parent numerical
calculation is duplicated, and no existing file is changed.

## Decision

The proposed conformal weight, Jacobi shell collapse, and positive causal
stress coefficient are consistent with the canonical free-field
normalization. Their derivations are given below, rather than inferred
from scalar KG residuals or agreement with a prepared metric.

The resulting identity is a leading vacuum mixed matrix-element identity
after global angular projection. It is not the complete unprojected SK
operator identity or the physical single-graviton projector. The actual
real-time probe is smooth enough for the shell sum and its initial jets;
its Fourier coefficients have arbitrarily high polynomial decay, not the
exponential decay supplied by the separate Euclidean preparation gap.

There is an exact central causal-free region `r<11/13` at global time
zero. All local scalar and Hessian jets vanish there. A boundary-clock-
fixed areal lapse still depends on stress outside that region. The exact
center formula below proves a nonzero initial lapse and time derivative
for this actual positive symmetric bump, without numerical quadrature.
The interior lapse is locally a time-coordinate perturbation, not local
curvature propagation.

## Fixed Inputs

Use the canonical minimally coupled scalar of mass squared `-3/4`,
standard dimension `Delta=3/2`, and `Q=:O^2:/sqrt(2)` with unit-normalized
boundary `O`. The symmetrized bilinear stress `S_munu(u,v)`, oscillator
normalization, and weak operator domain are those derived in the
[constraint operator review](holographic_bulk_constraint_operator_review_20261004.md).
In particular, symmetrization includes the factor one half, scalar mode
pairs are ordered, and no improvement of the minimal stress is included.

The external real probe is exactly that in
[the advanced scalar implementation](../scripts/holographic_bulk_compact_pair.py):
the product of the unit-height smooth bumps centered at plane time `s=1`
and position `b=2`, both with width `.3`. Its support is
`s in (.7,1.3), b in (1.7,2.3)`. It is not a Euclidean preparation source.
Define the Hermitian smeared operator

```text
Q_P(j)=integral ds db j_P(s,b) Q_plane(s,b).                       (1)
```

The earlier actual compact preparation remains angularly uniform, with
positive Euclidean gap `1/2` and its original moment `M_c`. No statement
here presumes its order-G primary mixing has been determined. For (1)
only the leading free composite and its fixed conformal law are used.

## Source Map and Measure

Let global cylinder source coordinates be `(T_b,Phi_b)` and set

```text
T_b=atan(s+b)+atan(s-b),
Phi_b=atan(s+b)-atan(s-b),
Omega=1/2 sqrt((1+(s+b)^2)(1+(s-b)^2)).                           (2)
```

The chosen branches are unambiguous on the entire compact probe. The
inverse map is
`s=sin(T_b)/(cos(T_b)+cos(Phi_b))`,
`b=sin(Phi_b)/(cos(T_b)+cos(Phi_b))`, and
`Omega=(cos(T_b)+cos(Phi_b))^-1`. Differentiating the null coordinates
`T_b+/-Phi_b=2atan(s+/-b)` gives

```text
-ds^2+db^2=Omega^2(-dT_b^2+dPhi_b^2),
ds db=Omega^2 dT_b dPhi_b,
Q_plane=Omega^-3 Q_cyl.                                         (3)
```

Consequently the zero-spin spectral coefficient is exactly

```text
B_E=integral ds db j_P(s,b) Omega^-3 exp(i E T_b)
   =integral dT_b dPhi_b j_P(s,b) Omega^-1 exp(i E T_b).           (4)
```

There is no second Jacobian in the first line. There is also no extra
`1/(2pi)` from the probe: that factor belongs to the *observation angular
average*. Changing to cylinder measure and retaining `Omega^-3` would
be a different source. Reversing the sign of `E T_b` would select the
opposite Wightman ordering, not a harmless convention change.

For the proposed fixed-`b` time-density implementation, a useful exact
check is

```text
partial_s T_b = 2(1+s^2+b^2)/[(1+(s+b)^2)(1+(s-b)^2)] > 0,
ds/dT_b = [(1+(s+b)^2)(1+(s-b)^2)]/[2(1+s^2+b^2)].               (5)
```

Its integrand is `j_P Omega^-3 ds/dT_b`, integrated over `b`, not
the cylinder two-coordinate Jacobian. These are two equivalent changes
of variables when used separately.

Monotonicity in `s` and `b` also gives the exact bounds

```text
0 < T_min=atan(7/29) < T_b < T_max=atan(13/11) < pi/2.            (6)
```

Thus a fixed initial-time neighborhood lies strictly before every probe
insertion. This is where the advanced identification below is made.

## Generating Function and the Shell Collapse

Write `A=1+r^2` and, for a boundary point, define

```text
D_g=sqrt(A) cos(t-T_b)-r cos(phi-Phi_b),
K_d=[2D_g]^-d,
B_bulk,bdy=(1/sqrt(2pi)) K_(3/2).                                (7)
```

The branch is fixed by positive frequency in the observation time:
start with `t -> t-i epsilon`, `epsilon>0`. The normalization in (7)
follows from the canonical KG modes and
`O=sqrt(2pi) lim r^(3/2) phi_free`; at `r=0` its mode sum is
`(1/sqrt(2pi))[2cos(t-T_b-i epsilon)]^(-3/2)`.

Since `D_g` is a boundary-null embedding linear form,
`nabla_mu nabla_nu D_g=g_munu D_g` and `(nabla D_g)^2=D_g^2`.
It follows algebraically that

```text
H_munu[K_3]=12 K_3 partial_mu(log D_g) partial_nu(log D_g)
            -4 g_munu K_3,
S_munu(B_bulk,bdy,B_bulk,bdy)=3 H_munu[K_3]/(32pi),
H_munu[f]=nabla_mu nabla_nu f-g_munu f.                           (8)
```

For example the derivative coefficient is `(3/2)^2/(2pi)` and the
metric coefficient is `-3/(8pi)`, reproducing (8). This uses the mass
term in the *minimal* stress; it would change for an improved stress.

Here is an explicit scalar generating check that includes every shell.
Put `w=exp(-i(t-T_b)-epsilon)`, `y=w^2`, and
`xi=(1-r^2)/A`. Angular integration of `(a-b cos(theta))^-3` gives

```text
<K_3>_phi
 = A^-3/2 w^3 [1+(3-xi)y+y^2]/(1+2xi y+y^2)^(5/2)
 = sum_(k>=0) R_k(r) w^(3+2k),
R_k=(-1)^k W_k A^-3/2 P_k^(0,2)(xi),
W_k=(k+1)(k+2)/2.                                               (9)
```

The first equality follows from
`<(a-b cos(theta))^-3>=(2a^2+b^2)/(2(a^2-b^2)^(5/2))`, initially
in its convergent complex domain. The second is the weighted Jacobi
generating identity. At `r=0` it reduces to
`w^3/(1+w^2)^3`, fixing both `(-1)^k` and `W_k`. At the conformal
boundary the radial coefficient is `R_k~W_k^2 r^-3`; replacing it by
`W_k r^-3` would lose a second descendant coefficient.

Expanding the left side of (8) in the scalar modes, then performing
the angular average, keeps precisely
`I=(p,q), J=(k-p,k-q), 0<=p,q<=k`. Extracting each energy coefficient
in the convergent generating series proves

```text
sum_(I,J in shell k, ordered) c_I c_J S_munu(u_I,u_J)
 = 3 H_munu[R_k(r) exp(-i E_k t)]/(32pi),
E_k=3+2k.                                                       (10)
```

Thus this collapse is stronger than a scalar KG check: it fixes the
stress components, ordered-pair multiplicities, and normalization. It
does not say that every two-scalar vector in the shell is the same state.
It is the special coefficient combination selected by the derivative-free
local composite `Q`. The auxiliary dimension-three scalar is not a new
fundamental particle or a physical zero-spin free graviton.

The angular average in (9)-(10) is an average of global tensor components
under rotations. The global metric and connection are rotation invariant,
so averaging commutes with `H`. The resulting `tphi` and `rphi`
components vanish. This is the parity-even sector, not an extension of
the diagonal areal map to arbitrary angular-momentum-zero Fock states.

## Causal Sign and the Exact Plane Bank

Let

```text
Psi_j(t,r)=sum_k B_(E_k) R_k(r) exp(-i E_k t),
alpha=3/(16pi sqrt(2)).                                         (11)
```

The two Wick contractions with `Q=:O^2:/sqrt(2)` multiply (10) by
`sqrt(2)`, yielding the projected leading mixed Wightman function

```text
< :T_munu:(t,r) Q_P(j)>_angular-average = alpha H_munu[Psi_j].     (12)
```

For the real probe and Hermitian stress, reversing the operator order
complex conjugates (12). Hence

```text
q_bar=-2 Im Psi_j,
i <[:T_munu:(t,r),Q_P(j)]>_angular-average
       =alpha H_munu[q_bar].                                    (13)
```

This verifies the positive coefficient in the question. The earlier
prepared-state tangent contains the minus sign from differentiating the
Euclidean source exponential and includes ket plus bra; its negative
coefficient must not be imported into (13). For a complex test source,
use the linear difference of the two banks, rather than `-2 Im` of a
single source-linear expression.

The plane scalar kernel is
`K_P=z^3/[z^2+(x-b)^2-(t_P-s)^2]^3`. The bulk coordinate map gives

```text
K_P=Omega^-3 K_3.                                               (14)
```

At an observation earlier than the probe, continuation
`t_P -> t_P-i0` puts its denominator on the lower bank. In particular

```text
(d-i0)^-3=PV(d^-3)+(i pi/2) delta''(d),
-2 Im K_P=-pi z^3 delta''(z^2+(x-b)^2-(t_P-s)^2).                 (15)
```

Integrating the future root `s=t_P+R`, `R=sqrt(z^2+(x-b)^2)`, gives

```text
q_A(t_P,z,x)=-(pi z^3/8) integral db
 [j_ss(t_P+R,b)/R^3-3j_s(t_P+R,b)/R^4+3j(t_P+R,b)/R^5].          (16)
```

This is the frozen `plane_jet` sign and normalization, also derived in
the [scalar-bank review](holographic_bulk_compact_scalar_review_20261004.md).
There is no additional retarded/advanced sign to apply on top of (15).
Equations (4), (9), and (14)-(16) prove that (13)'s `q_bar` is the
angular average of that exact advanced scalar in the initial neighborhood.
This plane comparison is local in time at each finite radius, uniformly
on compact radius sets. It does not assert a single plane-chart time
neighborhood valid through global radial infinity.
The spectral formula is a global commutator; labeling it advanced at
arbitrary observation times after the probe, or after global reflected
returns, would require the appropriate support prescription.

## Smooth Real-Time Source and Jet Convergence

Define the zero-spin cylinder density

```text
F(T)=integral dPhi j_P(s(T,Phi),b(T,Phi)) Omega(T,Phi)^-1,
B_E=integral dT F(T) exp(i E T).                                 (17)
```

Extend it by zero outside its compact support. The map (2) is smooth
with bounded derivatives on this support and the bumps vanish to all
orders at their support boundary, so `F` is compactly supported and
smooth. For every integer `N>=0`, integration by parts gives the explicit
finite seminorm bound

```text
|B_E| <= E^-N ||F^(N)||_L1,
||F^(N)||_L1 <= integral dT dPhi
       |partial_T^N [j_P(s(T,Phi),b(T,Phi)) Omega^-1]|.           (18)
```

There is no endpoint term. Equations (5) and (18) apply equally to
the fixed-`b` representation of the same density. Positive Lorentzian
source time is not a positive Euclidean damping width; exponential
spectral decay must not be asserted for this merely smooth bump.

The Jacobi endpoint bound and derivative formula give, for fixed
nonnegative integers `m,l`,

```text
|partial_r^m partial_t^l (R_k exp(-i E_k t))|
 <= C_(m,l) A^(-(3+m)/2) (1+k)^(4+2m+l).                         (19)
```

One way to see the power is to use
`|P_k^(0,2)|<=W_k` and
`d^j P_k^(0,2)/d xi^j=2^-j(k+3)_j P_(k-j)^(j,2+j)`.
The latter polynomial has endpoint bound of order `k^(j+2)`;
including its prefactor and `W_k` gives `k^(4+2j)`.
Derivatives of `A^-3/2` and `xi` give the radial weight in (19).

Taking `N=12` in (18) suffices for absolute, uniform convergence of
all scalar derivatives of total order at most three, with the indicated
radial weights. This includes `q`, its initial time jet, `H[q]`, and
the ordinary time derivative of all components of `H[q]`. For example
the worst scalar third-radial-derivative series is bounded by a constant
times `||F^(12)||_1 sum_(k>K) (1+k)^(-2)`.
This is a finite source-seminorm control, not a claimed numerical error
certificate for a particular sampled Fourier bank. High-frequency source
aliasing still has to be controlled independently of shell truncation.

The bounds also license the radial lapse integral and its required time
derivatives for this fixed probe. If `w=1/A`, then
`I=(1/2) integral_0^(1/A) q(w)dw`. For a finite shell sum through `K`,
its integrand is `w^(3/2)` times a polynomial of degree `K`.
The proposed 513-point Gauss-Jacobi rule is therefore polynomially exact
through shell 1024, apart from floating-point/source-coefficient errors.
This finite polynomial fact does not validate the computed Fourier bank
or replace the continuum bound (18).

## Global Initial Jet Versus the Plane Jet

The observation map in a neighborhood of global time zero is

```text
C=sqrt(A),   D(t)=C cos(t)+r cos(phi),
t_P=C sin(t)/D(t),   z=1/D(t),   x=r sin(phi)/D(t).               (20)
```

For every finite `r` the entire initial circle has `D(0)>0`, so no
angular patch is missing. The bulk scalar has no extra Weyl weight.
Transform `H[q]` as a covariant tensor and only then angular-average
its global components. Averaging plane components before the Jacobian
is a different operation.

At time zero let `D=C+r cos(phi)`. The Jacobian `J^a_i`, with plane
rows `(t_P,z,x)` and global columns `(t,r,phi)`, is

```text
J = [ C/D,          0,                     0                  ]
    [ 0,     -(r/C+cos(phi))/D^2,      r sin(phi)/D^2          ]
    [ 0,       sin(phi)/(C D^2),      r(C cos(phi)+r)/D^2      ]. (21)
```

In particular `q_t=(C/D) q_(t_P)`. The second scalar time derivative is

```text
q_tt=(C/D)^2 q_(t_P t_P)+(C/D^2)q_z
                         +(C r sin(phi)/D^2)q_x.                (22)
```

The last two terms are essential if ordinary scalar derivatives are
used. Alternatively, the supplied covariant plane tensor obeys exactly
`H_global=J^T H_plane J`. For its initial time jet one needs

```text
partial_t H_global
 = (partial_t J)^T H_plane J + J^T H_plane (partial_t J)
   + J^T [(C/D) partial_(t_P) H_plane] J.                        (23)
```

At time zero the nonzero entries of `partial_t J` are

```text
partial_t J^(t_P)_r=-cos(phi)/(C D^2),
partial_t J^(t_P)_phi=C r sin(phi)/D^2,
partial_t J^z_t=C/D^2,
partial_t J^x_t=C r sin(phi)/D^2.                                (24)
```

Thus multiplying a plane tensor time derivative by `C/D` alone is
insufficient. No source coordinate is differentiated in (22)-(24):
the probe is held fixed. At large global radius some angles approach
the edge of the plane chart; global weighted bounds such as (19), not
an unproved uniform bounded-plane-chart assumption, control that limit.

## The Constraint Response and the Causal-Free Center

For the auxiliary scalar, `E^(1)[H[q]]=H[q]/2`. Combining this with
Einstein normalization and (13) gives

```text
kappa_c=16pi alpha=+3/sqrt(2),
i <[delta g_TT,Q_P(j)]>/G = kappa_c H[q_bar]                     (25)
```

for the specified particular TT representative. This does not promote
it to a physical free-graviton field. With regular center and fixed
boundary clock the corresponding diagonal areal representative is

```text
I(t,r)=integral_r^infinity u q_bar(t,u)/(1+u^2)^2 du,
a=kappa_c (r^2 q_bar-r A partial_r q_bar),
b=-kappa_c (q_bar-r partial_r q_bar+I_tt)/2,
C_rr=-a/A^2,   C_tt=-a-2A b=kappa_c(q_bar+A I_tt).               (26)
```

Here `C` denotes the causal metric response divided by `G`, equivalently
the previous constraint map applied to the real stress (13). Its time
constraint is `a_t=-16pi r A [alpha H_tr(q_bar)]`; its initial time
derivative must be retained. Normalizable falloff and smooth center
exclude an added homogeneous mass mode; vacuum-to-two-scalar energy
matrix elements vanish. Fixed boundary clock removes the remaining
homogeneous lapse freedom, not lapse induced by external matter.

The causal-free radius can be proved without summing shells numerically.
The earliest boundary arrival from radius `r` is
`arctan(1/r)`. Equivalently at time zero,

```text
D_g >= sqrt(A) cos(T_max)-r > 0
              whenever r < cot(T_max)=11/13.                   (27)
```

The lower and upper banks then coincide and are real for every probe
point and every observation angle. There is an open time neighborhood
with the same property. Therefore `q_bar`, `H[q_bar]`, and all their
local initial time/radial jets vanish in this open central region.
Finite shell truncations need not display this exact cancellation;
small nonzero values there are not evidence for continuum local support.

Equation (26) nevertheless allows, in this region,

```text
a=C_rr=0,     b=-kappa_c I_tt/2,
C_tt=kappa_c A I_tt,
partial_r I=0.                                                  (28)
```

The center integral below determines `I_tt` and its time derivative
analytically. Regardless of their values, (28) is locally generated by
the time reparametrization `v^t=-kappa_c I_t/2`, `v^r=0`:
`(Lie_v g0)_tt=kappa_c A I_tt`. It solves the local vacuum equation
and need not vanish relative to the boundary-fixed clock. Removing it
locally does not authorize dropping a finite QES or other surface charge.

## Exact Center Lapse

At the center the radial integral for one shell is

```text
I_k(0)=(-1)^k W_k/2 integral_0^1 w^(3/2) P_k^(0,2)(2w-1) dw
      =3 W_k/[E_k(E_k^2-4)],
W_k=(E_k^2-1)/8.                                               (28a)
```

Indeed shifted Rodrigues and `k` integrations by parts give

```text
integral_0^1 w^(3/2) P_k^(0,2)(2w-1) dw
 =(-1)^k (1/2)_k Gamma(5/2)/Gamma(k+7/2).
```

The endpoint terms vanish. The gamma ratio then gives (28a), including
the sign cancellation and the factor one half from `I`. Thus

```text
I_tt(t,0)=3/4 Im sum_(E=3,5,...) B_E
                        E(E^2-1)/(E^2-4) exp(-i E t).           (28b)
```

This source-smeared series converges absolutely by (18). To evaluate it
before source integration, use the following Abel/distribution identities
on the open interval `0<tau<pi`:

```text
Im sum_(E=3,5,...) E exp(i E tau) = -sin(tau),
sum_(E=3,5,...) E sin(E tau)/(E^2-4)
                       = pi cos(2tau)/4+sin(tau)/3.             (28c)
```

The first follows from the odd-mode geometric sum with the `E=1`
term removed. For the second, write
`E/(E^2-4)=[1/(E-2)+1/(E+2)]/2` and shift indices. Including
`E=1` gives `cos(2tau) sum_(odd E>=1) sin(E tau)/E`, which is
`pi cos(2tau)/4`; removing its `-sin(tau)/3` term gives (28c).
These are identities away from the endpoint distributions, not ordinary
absolute convergence claims for the unsmeared first series.

Because `E(E^2-1)/(E^2-4)=E+3E/(E^2-4)`, the sine terms cancel.
Pairing with the smooth probe supported strictly in `0<T_b-t<pi` gives
the exact formulas

```text
I_tt(t,0) = (9pi/16) integral ds db j_P Omega^-3 cos(2(T_b-t)),
I_ttt(t,0)= (9pi/8)  integral ds db j_P Omega^-3 sin(2(T_b-t)).    (28d)
```

An Abel regulator may be inserted first; (18) then permits its removal
after source integration. There is no discarded endpoint/contact term
in this initial neighborhood, since the support stays away from both
`tau=0` and `tau=pi`. Equation (28d) must not be extrapolated across
those endpoints without the distributional terms.

For the actual nonnegative, nonzero probe, `I_ttt(0,0)>0` immediately:
all `T_b` lie strictly between zero and `pi/2`. Also `I_tt(0,0)>0`,
although `cos(2T_b)` is not positive on the entire support. Here is a
direct bound using the actual bump symmetry `j_P(s,b)=j_P(2-s,b)`.
Set `G(s,b)=Omega^-3 cos(2T_b)`. On the full probe rectangle,
`Omega^2>=29/10` and `cos(2T_b)>=-24/145>-1/6`; thus any negative
`G` has magnitude less than `1/24`. Negativity requires `s>6/5`
and `b<19/10`. Its reflected partner has
`7/10<2-s<4/5`, `17/10<b<19/10`, where

```text
cos(2T_b) >= 3201/5249 > 3/5,
Omega^2 < 5, hence Omega^3 < 12,
G(2-s,b) > 1/20 > |G(s,b)|.                                   (28e)
```

Pair the `s>1` half of the integral with `2-s<1`; positive terms stay
positive, and every negative term is outweighed by its equally weighted
positive partner. This proves strict positivity without relying on a
prototype numerical lapse or a high-shell cancellation. Since `I` is
independent of radius throughout the causal-free region,
`C_tt/A=kappa_c I_tt>0` and its initial time derivative is positive
there, while `C_rr=0`. These are gauge-fixed component statements.
They neither remove the finite-surface charge nor establish physical
acausal propagation.

## Interpretation and the Remaining Discriminant

The exact projected relation established here is

```text
i <[C[:T_free:](0,r),Q_P(j)]>
       = C[alpha H[q_bar]](0,r),                               (29)
```

with the specified weak domains, angular/parity projection, and regular-
center/fixed-clock constraint map. Together with its time derivative,
this is the initial matter term identified in the
[operator review](holographic_bulk_constraint_operator_review_20261004.md).
The projection itself is spatially nonlocal. In addition, `C_tt` samples
the complete outer radial interval. A claim of unprojected spacelike
commutator support cannot be inferred from (29), nor disproved merely
by the nonlocal form of its defining integrals.

The [global sector review](holographic_bulk_graviton_sector_review_20261004.md)
excludes a regular physical free `m=0` graviton. A nonzero (29) would
therefore reject a completion that retains only that free projector and
sets initial particular/constraint data to zero. It would not refute
the interacting mixed correlator in the paper. Appendix E of the archived
[2512.11754v2](../data/derived/holographic-model-audit-v1/2512.11754v2.txt)
already distinguishes real-time interaction insertions from Euclidean
preparation. Whether its covariant contour kernel, constrained brackets,
or boundary terms supply (29) is the required field-map question.

In particular, (4.31)-(4.33)'s homogeneous mode cut, (4.35)-(4.38)'s
mixed response identification, and the spacelike-support restriction
after (4.48) cannot all be identified with this reduced gauge solely
from one-leg agreement. The nonzero central lapse established by (28d)
is a concrete gauge/clock-support diagnostic, not by itself a violation
of physical microcausality.

The smallest remaining comparison is to locate (29) and its initial jet
in the original contour prescription, retaining the finite boundary
current and source term in the inhomogeneous symplectic identity. An
off-shell kernel may already contain this contribution; adding another
copy would double count it. This review neither computes that comparison
nor infers an unprojected SK, original six-dimensional common-limit,
modular, QES-charge, or entropy result.

## Verification and Provenance

This review checks the analytic content of the
[prospective protocol](holographic_bulk_initial_commutator_protocol_20261004.md),
not the parent's spectral/plane numerical output. The parent reports
that the uniform-angle prototype failed and is retained; neither its
component values nor the proposed refinement are premises of this review.
The identities are
standard free-field, conformal-map, and constraint consequences, not a
novelty claim. No new external source was needed. Read-only hashes:

```text
scripts/holographic_bulk_compact_pair.py
3ce1b36e956c86467032dd180d3386a94fd84bd476156a56d9bd74e695bd25a3
scripts/holographic_bulk_source.py
ccd9dd03e780b6f910565c969a2dd3d1216b73be6d4b3ea597d1b3caa60c0803
docs/holographic_bulk_constraint_operator_review_20261004.md
3da06d78fd49df246dfc95a2f97cf1d28688e729e4d38267059d2fc3f3cd6284
docs/holographic_bulk_graviton_sector_review_20261004.md
615eb8d032832b00f619c50daa38a6955db53327d7b860b82f88e555c8f45dd4
docs/holographic_bulk_compact_scalar_review_20261004.md
90992105b79226bee293f1f91de09af620a3bb0134863c8a952b95b1b341b8aa
data/derived/holographic-model-audit-v1/2512.11754v2.txt
31bfc7330302dce594c097cf5291a393ba65672ae45dd431706c2435f027a3f7
```

No further computation is started by this bounded review.
