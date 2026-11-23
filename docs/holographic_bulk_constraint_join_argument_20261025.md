# A source-contracted scalar constraint coefficient at the replica join

2026-10-25. Parent derivation with separately assigned internal challenges.
This calculation uses the original finite-collar source and the same
EH/GHY action. It is a Euclidean regular/excess coefficient, NOT the
continued physical T2 or the full Res_EL. No scalar source is replaced
and no numerical source campaign is started.

## 1. Continue the actual canonical block, including its source signs

Use the complete Poincare slice H2, `gamma=z^-2(dx^2+dz^2)`, Euclidean
time y and `N=1/z`. The scalar constraint operators are
`A=-Delta_gamma+2`, `G=A^-1` on the existing complete-slice domain.
For the Euclidean tensor attachment K put
`rho=K_(n_E n_E)`, `sigma=gamma^ij K_ij`, `j_i=K_(n_E i)`.
These are attachment components, not a redefinition of the state sign.

The scalar Euclidean ADM action is minus the Lorentzian potential
block CR5. Its metric coupling in the exponent is
`+<h,K>/2=+<n,rho>+<N psi,sigma>+...`. Thus

```text
I_s=-(1/(2 kappa))<(psi,n),[4N,A;A,0](psi,n)>
                                      -<N sigma,psi>-<rho,n>,
psi=-kappa G rho,
n=-kappa G(N sigma)+4kappa G N G rho.                  (CJ1)
```

The negative scalar Gaussian block is treated on its inherited contour,
not as a positive probability distribution. The independent geometric
constraint check is `E_(n_E n_E)=-A psi=kappa rho`.
The mixed coefficient of log Z induced by this block is

```text
C_s(A,B)=kappa int dy [
 4<G rho_A,N G rho_B>-<N sigma_A,G rho_B>
                                  -<N sigma_B,G rho_A>]. (CJ2)
```

Both half-vertices are already included. For example it equals the
scalar-constraint part of `(1/4)<K_A,D K_B>`, not another quarter of
CJ2. The vector term obtained from CR7 is
`+kappa int dy <L G1 j_A,N L G1 j_B>`. These signs also follow from
`rho_L=-rho_E`, `j_L=i j_E`, `sigma_L=sigma_E` in the original
Lorentzian induced action. Charged-coordinate couplings, endpoint
one-forms and action faces remain separate blocks of the SAME action.
More precisely CJ2 is the constraint/constraint Schur term with retained
charged coordinates set to zero. It must not be appended again to a
full inverse that already contains it, or identified by itself with a
gauge-independent subblock of the harmonic propagator.

## 2. The spatial kernel is explicit

For q=(x,z), p=(x',z'), put

```text
c=cosh d(q,p)=[(x-x')^2+z^2+z'^2]/(2zz'),
G(q,p)=Q1(c)/(2pi),
Q1(c)=(c/2)log((c+1)/(c-1))-1.
```

The logarithmic singularity has the two-dimensional Green normalization
and Q1 decays at the outer endpoint. The weighted inverse sandwich
has a useful closed kernel:

```text
H(q,p):=(G N G)(q,p)
 = (partial_z+partial_z')G(q,p)/4
 =-(N(q)+N(p))(c-1)Q1'(c)/(8pi),
H(q,q)=N(q)/(8pi).                                    (CJ3)
```

To derive it set `V=grad N=-partial_z`. Since Hess N=N gamma,
`[A,V]=2NA-4N`. Hence `[G,V]=-2GN+4GNG`. The H2 adjoint is
`V^dagger=-V-2N`; expressing the commutator as a kernel gives CJ3.
This argument needs the same complete-slice endpoint domain. For
compact tests the Green falloff makes the boundary integrations
vanish. The [Green/domain review](holographic_bulk_constraint_green_join_review_20261025.md)
GJ6--18 supplies the weighted extension to the actual source. GNG is
a nonnegative form on its weighted domain; it is NOT bounded on all
unrestricted L2(H2). No new RT boundary condition has been imposed.

The scalar source kernel in CJ2 is therefore

```text
F_y(q,p)=4 rho_b(y,q) H(q,p) rho_c(y,p)
 -N(q)sigma_b(y,q)G(q,p)rho_c(y,p)
 -rho_b(y,q)G(q,p)N(p)sigma_c(y,p).                     (CJ4)
```

No unknown inverse remains in this scalar kernel. It still must be
integrated with the original sources, measures and contour labels.

## 3. An instantaneous kernel is not local in modular angle

Work on the smooth replica cover and pull it to H3 using RS5--8.
The original angular period2pi alpha becomes2pi. The regular/excess
boundary is now at2pi/alpha. Write
`delta=2pi(1-1/alpha)`; for alpha near1 the excess is
`2pi-delta<theta<2pi`.

In the Poincare coordinates of that H3,

```text
theta=atan2(2ay,a^2-x^2-y^2-z^2) mod2pi,
a=tan(pi/8),
v(q)=(a^2-x^2-z^2)/(2a),     v_+(q)=max(v(q),0).
```

For `0<delta<pi/2`, the excess condition is EXACTLY

```text
-b_delta(v_+(q))<y<0,
b_delta(v)=2v tan(delta)/[1+sqrt(1+(2v/a)tan(delta)^2)],
b_delta(v)=v delta+O(delta^3),  0<=v<=a/2.             (CJ5)
```

This follows by solving the angular inequality; it is not a guess
of a half-delta at the join. The Poincare constraint inverse is local
in y but nonlocal in q,p. For b attached to the regular region and c
to the excess region its scalar block is consequently

```text
C_s,RX(delta)=kappa int dSigma_q dSigma_p
 int_(-b_delta(v_p))^(-b_delta(v_q)) dy F_(alpha,y)(q,p)
                         *1_(v_p>v_q).                (CJ6)
```

Here F uses the actually transported source on the alpha cover; it
is not obtained by resetting its heat, radial, cap or center data.
The formula concerns bulk metric vertices of that source. Direct
preparation rows retain their P_b/P_c tags and are not silently
relabelled as an excess bulk vertex.

If F_(alpha,y) has the stated source-domain dominated limit at
alpha=1,y=0, this yields the source-contracted first join coefficient

```text
J_s,RX=lim_(delta->0+) C_s,RX(delta)/delta
 =kappa int dSigma_q dSigma_p
       [v_+(p)-v_+(q)]_+ F_0(q,p).                    (CJ7)
```

For the same real reflected source on both slots F_0 is symmetric,
so CJ7 equals `(kappa/2) int |v_+(p)-v_+(q)| F_0(q,p)`.
The reverse source placement has its own labels; it is not an extra
factor two inserted into this ordered coefficient.

Points outside the initial right disk have v_+=0. They can contribute
when the other point is inside. Their modular angle at y=0 is pi,
so this is an explicit coupling to the middle of the cap, consistent
with the earlier radial-contact observation. Both points need not
be at the RT curve or at the same contour join. A spatially local
kernel proportional to delta_H2(q,p) would instead give zero in CJ7.

## 4. Insert the original source, not a manufactured stress

In the Poincare preparation gap, Pprep=0. Write the original legs
`L_c`, their Euclidean orthonormal derivatives `d_a L_c=z partial_a L_c`,
and keep the original positive ket-plus-reflected-bra center measure.
At y=0 the actual cap tensor gives

```text
rho_0=(1/sqrt(2)) int dJ(c)
 [(d_y L_c)^2-(d_x L_c)^2-(d_z L_c)^2+(3/4)L_c^2],
sigma_0=-sqrt(2) int dJ(c)[(d_y L_c)^2-(3/4)L_c^2].     (CJ8)
```

Reflection makes the integrated j_i(0) zero, but does not set rho_0
or sigma_0 to zero. Thus the vector block has zero coefficient at
this first small-window order after the full reflected source is
integrated. An individual ket, a separately tagged center, or a
nonzero-y vector response does not have that cancellation.

CJ4/CJ7/CJ8 is an explicit original-source scalar coefficient. The
Green/domain review proves its absolute convergence on complete H2
for the actual fixed alpha=1 source. A value or proof of nonzero for
the COMPLETE integral has not been obtained.

The useful bounds are `rho,N rho,N sigma in L2(dSigma)` and
`0<=H(q,p)<=(N(q)+N(p))G(q,p)/2`. The latter follows directly from
`Q1(c)=int_0^1 t^2/(c^2-t^2)dt`. Together with the already derived
gap-uniform source envelope `C z^3/(1+x^2+z^2)^3`, they give absolute
domination including the simultaneous boundary/infinity endpoints.
They do not rely on cancellation of the signed integrand.

For the genuinely transported alpha source, the exact remaining
condition is GJ17: uniform continuity over the shrinking y strip
in `||rho||_2+||N rho||_2+||N sigma||_2`. The old fixed-source proof
does not establish this noncompact-family condition. No alpha-dependent
source derivative contributes to the first coefficient IF that
continuity holds; it cannot simply be assumed by resetting the source.

The exact finite source data already saved in the scalar spectral
receipt can test pointwise CJ4/CJ7 density without regenerating data.
Such a test cannot prove a nonzero integrated coefficient or bound
unmeasured tails. The small-window operation is an EUCLIDEAN derivative.
The primary's T2 is continued first and then limited; those operations
are not identified here. The other canonical blocks, source rows,
Noether volume and RT completion remain obligations of the full goal.

## 5. A nonzero source-specific Ward row, with its placement fixed

The [action review](holographic_bulk_euclidean_constraint_join_review_20261025.md)
EJ14--15 identifies an additional precise qualification. The maximal
York trace equation requires `2psi'-div beta=0`, whereas the isolated
constraint saddle for a tagged source gives

```text
2psi'-div beta=-2kappa G W_n[K],
W_n[K]=partial_y rho+N div j+2 D N.j,
W_n[chi_X K]=(partial_y chi_X)rho+N D chi_X.j
                         in the source-free preparation gap. (CJ9)
```

The bulk attachment is conserved in that gap. Multiplying it by the
angular window spoils that property at its endpoints; the regular
window has the opposite defect. Directly from CJ5,

```text
chi_X/delta -> v_+ delta(y),
W_n[chi_X K]/delta ->v_+ rho_0 delta'(y),
(2psi'-div beta)_X/delta ->-2kappa G(v_+rho_0)delta'(y). (CJ10)
```

These are weak limits on compact smooth tests for the actual fixed
reflected source. Reflection gives rho'(0)=0 and j(0)=0. The spatial
window derivative is O(delta) and multiplies j(-b_delta)=O(delta),
so it does not change CJ10. There is no additional RT delta: v_+
is continuous and vanishes at the disk boundary.

The coefficient in CJ10 is demonstrably not zero for this source.
The normalizable leg has `L_c=z^(3/2) l_c(x)+O(z^(7/2))` in the gap.
The positive Dirichlet image kernel gives

```text
l_c(x)=N_source/(2pi) int dr dX' r tau(r) f_c(X')
                 /[r^2+(x-x')^2+y'^2]^(3/2)>0,
rho_0=-(3sqrt(2)/4)z^3 int dJ(c) l_c(x)^2+O(z^5).     (CJ11)
```

Here N_source=sqrt(2pi), distinct from the lapse N=1/z. The original
tau and center measure are positive and nonzero. Thus v_+rho_0 is
nonzero on an interior patch near z=0, |x|<a, and injectivity of G
makes G(v_+rho_0) nonzero. This is an actual source statement, not
a manufactured scalar-stress witness.

For a compact, proper Euclidean normal displacement `zeta=F n_E`,
the variation of the half-vertex is `-int dy dSigma F W_n`.
Choose the FIXED test `F=y eta(y) chi(q) v_+(q)rho_0(q)`, where
eta=1 near0 and chi is smooth, nonnegative and supported in that
interior patch. Then the scaled variation tends to

```text
int dSigma chi(q)[v_+(q)rho_0(q)]^2 >0.                (CJ12)
```

The test is a gauge-variation probe, not a changed prepared source.
It establishes a required join row for the isolated windowed block.
It does not establish a nonzero full Res_EL: regular plus excess
cancels this Ward defect, and a complete change of representation
must retain the corresponding charged, source and matching contacts.
In particular it is not legitimate to interpret the isolated saddle
as satisfying all physical metric equations and then drop CJ9.
The genuinely transported-alpha and Lorentzian limits retain their
separate conditions stated above.
