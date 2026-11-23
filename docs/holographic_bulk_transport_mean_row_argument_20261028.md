# Assembled geometric transport of the direct scalar-closed mean row

2026-10-28. Parent argument under source-moment and optical-density review.
This composes the413-checkpoint window/chart results with the previously
UNREVIEWED raw-density candidate. The precise remaining hypothesis is
identified below. It concerns the original direct scalar-closed row as a
functional of the transported reference metric field, not every mixed
state/action term, a physical gravitational cut or an entropy value.

## TM1. Fixed raw coefficient and exact tensor transport

At each n, let C_n^{ab}(p) be the SAME original coordinate tensor density
of MM8, with mixed coefficients split between symmetric slots. First
convert it to the FIXED n=1 optical chart X=(theta,v,u) and physical frame,
giving D_raw,n relative to dmu3=cosh(v)dtheta dvdu. This is a definition
by pairing with a fixed reference-frame tensor, not a replacement of C_n
by a different stress tensor on g_n. Put K_raw,n=v D_raw,n.

Let Q_n be the ACTUAL relative-cut target chart of NC2, expressed relative
to Q_1=Id, with source-supported extension NC6--9. Its radial coordinate
is v_n=v l_n and the target time is normalized by t=n tau. Use the
source-supported uniform geometry/inverse bounds from that review.

In coordinate order(theta,v,u), the unit-radius target coframe is
E(v)=N(v)S(v), N=csch(v), S=diag(1,1,cosh(v)). The exact relative
covector-frame map and optical measure Jacobian are

```text
B_n(X)=E(v_n) DQ_n(X) E(v)^-1,
J_mu,n=cosh(v_n) det(DQ_n)/cosh(v),
D_n(Q_n X)=J_mu,n^-1 B_n D_raw,n B_n^T.                (TM1)
```

Both metric indices transform. B_n need NOT be orthogonal: the raw
source conversion uses the fixed reference frame, whereas Q_n pulls
back the n-dependent background. Calling B_n merely a rotation would
discard its symmetric metric variation. The original n=1 Poincare-to-
optical frame O_E used in the raw-density candidate IS orthogonal; these
are different maps. No extra volume factor is inserted into C_n.

## TM2. Explicit weighted density derivative

Write V=dot Q_1, ell=V^v/v and Omega=dot B_1. The reviewed chart preserves
v=0, so ell extends regularly there. Direct differentiation gives

```text
Omega=-coth(v)V^v I+diag(0,0,tanh(v)V^v)+S(DV)S^-1,
div_mu V=partial_theta V^theta+partial_v V^v
                              +tanh(v)V^v+partial_u V^u,
tr Omega=div_mu V-3coth(v)V^v.                         (TM2)
```

Equivalently Omega+Omega^T is the orthonormal-frame Lie_V g_1. Its
symmetric part generally survives. Since V^v=O(v), the apparent coth
factor does not introduce a boundary pole. Source-supported chart C2
bounds control the remaining terms. Omega includes the frame response
already required by the tensor pullback; it is not a new source vertex.

The exact weighted transport is

```text
K_n(Q_n X)=[l_n/J_mu,n] B_n K_raw,n B_n^T,
K_n=v D_n.
```

If the candidate supplies K_0=K_raw,1 in C1 on the closed compact source
collar, with bounded uniformly continuous derivatives, and a continuous
uniform raw secant dot K_raw, the conditional DT4 theorem gives

```text
dot K=dot K_raw-V.partial K_0+(ell-div_mu V)K_0
                                      +Omega K_0+K_0 Omega^T,
||[K_n-K_1]/(n-1)-dot K||_infinity ->0.                (TM3)
```

The source/metric geodesic coefficient derivative is dot K_raw. The
remaining terms transport the original density, both frame indices and
the evaluation point. They are not already contained in that FIXED-chart
coefficient derivative. Conversely adding another geodesic source row or
fixed-background thermal derivative here would count a part twice.

## TM3. Mean-row functional and the actual cap

On the admitted common transported reference realization, the scalar-closed
direct modular row is exactly

```text
M_n[H]=-int dtheta dmu_opt D_n(theta,Y):
                     int_R d tau W_1,theta(tau) H_E(tau,Y)-a_n I,
W_1,theta=1/[4sinh^2((tau+i theta)/2)].                 (TM4)
```

The time scaling, actual relative-cut angle, target interval scale,
coordinate/frame changes and source density are all in this same identity.
Source masks and weights remain at real Euclidean labels. Each metric
factor stays in its original word W, with its original Wick factors.
No unproved real Lorentzian implementation of the Euclidean cut rotation
is used. The metric realization and its cut are transported together.

For the original actual harmonic cap H, N_EP(H) is finite. The source has
a uniform angular margin, so |W_1,theta(tau)|<=C exp(-|tau|). TM3 therefore
implies the direct functional derivative with bound

```text
dot M[H]=-int dtheta dmu_opt (dot K/v):int d tau W H_E-dot a I,
|([M_n-M_1]/(n-1)-dot M)[H]|<=C epsilon_n N_EP(H)
                    +|[a_n-a_1]/(n-1)-dot a|, epsilon_n->0. (TM5)
```

The scalar/source part of centering is fixed by the actual finite trace;
C0 is not varied or recentered. For a centered free reference metric,
a_n=0 for this linear metric row at every n. For a prescribed noncentered
direction keep its actual trace derivative; do not assume it vanishes.
This is a continuous functional of H. It does not differentiate H as an
ordinary function or define pointwise geodesics on a rough quantum metric.

The independent window calculation at fixed physical angle/time needed
the stronger cap norms N_c,m with c>1-sigma. TM4's exact transported-time
description returns to the fixed window and N_EP after changing ALL other
ingredients consistently. They are complementary representations, not
two window contributions to add together.

## TM4. Remaining raw-density challenge and honest endpoint

The frozen candidate hash is
`64cc87e756301ca1ca401f342752e948c84bbbddcfca40e5a73747b2bc318fe2`,
`docs/holographic_bulk_modular_density_regularity_candidate_20261028.md`.
The moment reviewer is checking the original B0,Bi coefficients, base
derivatives and continuous raw secant. The optical reviewer is checking
the exact DR1 frame orientation, cancellation of v, exterior joins and
Gaussian cusp/infinity C1 extension. TM3--5 are not promoted to accepted
actual-source conclusions until those hypotheses have been established.

Even if they pass, this completes the geometric transport of the DIRECT
SCALAR-CLOSED mean row in the admitted free-product reference setting.
It does not supply a varying prepared b-cap response, general constrained
metric/scalar brackets, uncontracted quantum row, bulk minimal-action
Duhamel derivative, normalized full state jets or Q_AB. Nor does a local
isometry construct the missing full gravity/constraint/interface kernel.
The physical cut, state dictionary, surface/current/counterterm ledger,
selected E/L comparison and independent missing-matter feasibility gate
remain parts of the unchanged full goal. No new-physics claim follows.
