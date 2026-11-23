# Crossed trace response, finite boundary conversion and source normalization

2026-10-24. Prospective derivation after the reviewed two-stress ledger.
The previous goal turn was progress: it identified and checked the actual
crossed source and its nonzero canonical trace. Here the full original goal
remains active. We calculate a specified trace representative and its finite
boundary pairing; we do not identify the full physical graviton covariance,
the selected SK graph, or a renormalized entropy contribution.

## Action normalization and the finite polarized identity

Keep canonical minimal mass m^2=-3/4, D=3/2, unit-radius Euclidean AdS3,
and E[h]=8*pi*G*T. The bulk quadratic gravitational Taylor action is
integral h:E[h]/(32*pi*G); the scalar linear vertex is -integral h:T/2.
The full EH/GHY action also has boundary terms, which are not discarded by
writing this bulk representative. This normalization follows the existing
gravity-Hessian and two-stress action audits.

For any two KG solutions u,v put F=uv and S=S(u,v), with the canonical
polarized stress. Its trace is tau=-(Box-3)F/4. For h_conf=2 psi g,

```
E[h_conf]=-Hess psi+g(Box psi-2psi),
tr E[h_conf]=2(Box-3)psi,
I_conf,bulk = integral psi(Box-3)psi/(8*pi*G) - integral psi*tau.
```

Thus psi=-pi*G*F solves the trace equation. The remaining tensor source
Q=S-E[h_conf]/(8*pi*G) is conserved and traceless. This split does not
change the minimal scalar action. It does not fix its tensor boundary data.

For two such sources define the finite-region trace response pairing

```
B12_conf = integral_Omega S1:h_conf,2
         = (pi*G/2) integral_Omega F2(Box-3)F1.
B12_conf-B21_conf
 = (pi*G/2) integral_boundary (F2 n.grad F1-F1 n.grad F2).
```

This is the required finite Green term, not a proof of reciprocity on an
unspecified domain. Also, for a TT test t,

```
integral_Omega t:E[2psi g] = -integral_boundary n_a t^ab partial_b psi.
```

Hence trace/TT decoupling needs the appropriate boundary form or the already
proved Hilbert-domain conditions. The October15 L2 result cannot be imported
for point boundary insertions without checking its hypotheses. The full
action's mixed surface contribution is still to be matched to the actual
regulated source and gravitational state.

## Opposite-cap point sources and the scalar inverse

Use the Poincare chart g=z^-2(dz^2+dx^2+dy^2), two distinct boundary
points b,c with R=|b-c|>0, and the canonical mixed kernel

```
B_b(X)=(z/[z^2+|x-b|^2])^(3/2)/sqrt(2*pi),
F=B_b B_c,
tau_bc=(9/4) z^2 R^2 F/[(z^2+|x-b|^2)(z^2+|x-c|^2)] > 0.
```

The boundary two-point function is d_bc=R^-3. For the fastest scalar
G3=(-Box+3)^-1 on H3, G3(d)=exp(-2d)/(4*pi*sinh d), the product satisfies

```
F(X)=4 integral_H3 G3(X,Y) tau_bc(Y) dvol_Y,
psi=-4*pi*G G3 tau_bc=-pi*G F.
```

The proposed justification is Green's identity with the boundary retained.
At a fixed interior observation X, G3(X;z,x)=O(z^3) on compact boundary
patches. Near b or c, the integrals over x of |F| and |partial_z F| are
O(z^2) and O(z), respectively; the remote leg is separated by R>0.
Their lower-boundary Green form is therefore O(z^3). Away from those points
both factors have ordinary normalizable decay. The point at infinity can
be compactified to a boundary patch distinct from b,c, with the same
normalizable falloff. The integrable interior Green singularity gives its
usual delta normalization. These estimates fix this scalar particular
response without identifying the full tensor covariance.

There is an important domain distinction: near either boundary insertion,
F has nonzero order-one angular scaling on a joint small radial/spatial
shell, so its hyperbolic L2 integral has a logarithmic divergence. Fixed-
interior-point convolution existence is not the prior L2 source theorem.
The bilinear pairing below is correspondingly divergent even though this
pointwise scalar inverse exists. Smooth independent source smearing of a
single F and the correlated two-vertex exchange are different operations.

## Exact finite-cutoff trace pairing

Keep z>=epsilon>0, exhaust the other boundaries, and set G=1 when reporting
coefficients. Define H_epsilon=integral F^2 dvol and
Phi_epsilon=integral_(z=epsilon) n.grad(F^2) dSigma, n=-z partial_z.
For these elementary kernels (grad B_b)^2=(9/4)B_b^2. The product rule gives

```
Box(F^2)=4F(Box+3)F,
B_conf(epsilon)=integral S(B_b,B_c):[-2*pi*G F g]
              = -3*pi*G H_epsilon+(pi*G/8) Phi_epsilon.
```

The second term is a finite boundary conversion. It is not the QES charge.
The identity holds at finite epsilon; no integration-by-parts endpoint is
silently removed. In original coordinates,

```
B_conf/G = -9 R^2/(8*pi) integral_epsilon^infinity dz integral_R2 d2x
              z^5/[(z^2+|x-b|^2)^4 (z^2+|x-c|^2)^4].
```

Put delta=epsilon/R, s=delta^2, w=t(1-t). Feynman parametrization and
the planar integral give independent one-dimensional representations:

```
R^6 B_conf/G = -(45/2) integral_0^1 dt w^3
 [1/(8(s+w)^4)-w/(5(s+w)^5)+w^2/(12(s+w)^6)],
R^6 H = 3/(2*pi) integral_0^1 dt w^2
 [1/(6(s+w)^3)-w/(8(s+w)^4)],
R^6 Phi = -3/(2*pi) integral_0^1 dt w^2
 [6s^2/(s+w)^5-10s^3/(s+w)^6].
```

No fitted coefficient enters. A second representation uses

```
J(s)=integral_0^1 dt/[s+t(1-t)]
    =4 atanh(1/sqrt(1+4s))/sqrt(1+4s),
I_n=(-1)^(n-1) J^(n-1)(s)/(n-1)!,
R^6 H=[J+s I2-5s^2 I3+3s^3 I4]/(16*pi),
R^6 B_conf/G=-(3/16)[J+s I2+s^2 I3-19s^3 I4+26s^4 I5-10s^5 I6],
R^6 Phi= -3/(2*pi)[6s^2 I3-22s^3 I4+26s^4 I5-10s^5 I6].
```

J(s)=-2 log s+O(s|log s|) and I_n=2s^(1-n)/(n-1) plus lower terms
for n>=2. Consequently, as delta tends to zero,

```
R^6 H = log(1/delta)/(4*pi)-1/(16*pi)+O(delta^2 |log delta|),
R^6 Phi = -1/(2*pi)+O(delta^2 |log delta|),
R^6 B_conf/G = -(3/4)log(1/delta)+1/8+O(delta^2 |log delta|).
```

In particular the boundary conversion tends to -G/(16 R^6), not zero.
Changing the representative, homogeneous scalar data or full boundary
action can move terms between sectors; these values are not invariant
parts of a completed observable.

## Crossed graph factors and local quartic bookkeeping

The previous normalized source derivative has M_cross=8 S_bc tensor S_bc.
The canonical response h[T]=(1/2)<hh>T and the +(1/8)<hh>:M contribution
to log Z therefore give, for THIS trace representative,

```
W_cross,conf = 2 B_conf
 = G R^-6[-(3/2)log(R/epsilon)+1/4+o(1)].
```

For comparison, on external free scalar solutions the trace action is
-pi*G/8 integral phi^2(Box-3)phi^2. Up to its explicit integration-by-parts
boundary term it is +pi*G/2 integral phi^4. Its local vertex would be
written G*(12*pi)*phi^4/4!. This is a representation of an already present
trace response, NOT a new independent quartic in the fixed theory.
Adding it to the complete minimal graviton amplitude would double count.
For the two normalized Q insertions the associated contact gives
-6*pi*G*H; the difference from W_cross,conf is (pi*G/4)Phi, tending to
-G/(8 R^6). Neither equality licenses dropping its boundary conversion.
No physical anomalous dimension is inferred from this partial logarithm.

## Original compact-source projection

Transform the existing compact cylinder source to its declared Cayley plane:
w=-i(1+exp(tau+i phi))/(1-exp(tau+i phi)), Omega=2 exp(tau)/|1-exp(tau+i phi)|^2.
At leading Q dimension3, d2w J_plane=Omega^3 d tau dphi J_cyl.
The compact opposite caps have a strictly positive separation and bounded
Omega. The point-pair cutoff asymptotics are uniform on their supports.

Define the already computed leading ket norm N and a new logarithmic moment:

```
N=integral_caps J_-(b)J_+(c) |b-c|^-6,
L=integral_caps J_-(b)J_+(c) |b-c|^-6 log|b-c|.
```

For the fixed plane defining function and the displayed representative,

```
W_cross,conf/G = (3/2)N log epsilon - (3/2)L + N/4 + o(1),
W_cross,conf - W_local_contact -> -G N/8.
```

These are coefficients of a regulated normalization contribution, not
entropy. A source-dependent finite counterterm or a change of defining
function can change a displayed finite part. The complete interacting
composite normalization and the physical source prescription remain open.

For angularly uniform sources let T=1+s1+s2 and D_cyl=2(cosh T-cos theta).
A common angular rotation averages log Omega to log2-|tau|. Hence

```
L=integral_0^2 ds1 ds2 j(s1)j(s2)
 average_theta D_cyl^-3 [log(D_cyl)/2+log2-T/2].
```

This reduction can be checked against a direct Cayley-plane double-source
sum. Reuse the frozen compact norm in holographic-bulk-source-v1/report.json;
do not treat a new norm evaluation as a new physics result.

## Limits and provenance

The full trace-plus-tensor metric, all boundary/source vertices, line-sector
self-energy/contact completion, and the original modular volume/surface
identification remain required. No transverse projector or finite scalar
counterterm has been fitted. The scalar inverse and boundary Green estimates
need independent challenge before an integrated physical matter claim.

Primary records checked 24 October2026: [D'Hoker et al.](https://arxiv.org/abs/hep-th/9902042)
and [Bhattacharya--Parrikar v2](https://arxiv.org/abs/2512.11754v2).
The kernel conventions and action normalization are taken from existing
local reviewed derivations, not inferred from their abstracts. All new
formulas above are our explicit conditional derivations, not claimed novelty.
