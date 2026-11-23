# Complete Causal Boundary Flux: Argument and Controls

October 4, 2026. A bounded continuation of the unchanged
[bulk reconstruction goal](holographic_bulk_reconstruction_goal_20261001.md).
The [protocol](holographic_bulk_boundary_protocol_20261004.md) records the
prospective thresholds and failed algorithms. The independently authored
[boundary review](holographic_bulk_boundary_review_20261004.md) supplies a
compact-test argument and a noncommuting-regulator obstruction. Numerical
mode checks below are separate evidence, not a proof of that theorem.

## Quantity and Region

Use Lorentzian Poincare coordinates (z,t,Y), metric
`z^-2 diag(1,-1,1)`, fixed observation X=(1,0,0), and source depth e.
All displayed source indices of the complete corrected TT causal kernel
C are covariant. Observation tensor components are ordered
`(zz,zt,zY,tt,tY,YY)`. Keep the scalar-projector contribution and both
direct and reflected causal branches from the frozen
[global argument](holographic_bulk_global_argument_20261004.md).

The boundary quantity is

```text
I(e) = e integral_(u>0, all Y) du dY
       [C_X,zz q_A,e - C_X,zt q_A,u + C_X,zY q_A,Y],
R(e) = H[q](X)-I(e),  H_mn[q]=nabla_m nabla_n q-g_mn q.
```

The minus sign on the source time derivative is metric raising. The
lower radial face has the opposite outward-orientation sign, -I(e).
This control covers the full future Poincare half-space. It is NOT the
original Rindler vertex region and is not the complete selected diagram.

## Exact Probe and Unfitted Target

For the external profile `j(s,Y)=exp(-ps+ikY)`, s>0, p>0, use the exact
advanced scalar response, not a finite-width one-sided surrogate:

```text
q_A(u,z,Y)=q(z) exp(-pu+ikY),
q(z)=-(pi/4) z lambda^2 K2(lambda z), lambda^2=p^2+k^2.
q''=q'/z+(lambda^2+3/z^2)q.
```

At X, the independently differentiated target is

```text
H[q]=[q''+q'-q, -p(q'+q), ik(q'+q),
      p^2 q+q'+q, -ipkq, -k^2 q-q'-q].
```

No normalization, coefficient, cutoff extrapolation or state parameter
is fitted. The probe is not compact and does not replace the fixed
Euclidean-source prepared state. Compact tests require the separate
analytic argument, not an inference from these two mode families.

## Exact Angular Reduction and Canonical Finite Parts

Put `u=R cosh(theta), Y=R sinh(theta)` with
`R^2=1+e^2-2eZ` and `du dY=e dZ dtheta`. The observation is earlier than
the source; therefore C is minus the positive-time discontinuity used
in the global batch. The complete contraction has overall factor -e^2.
The source raised-gradient vectors are `(q',0,0)` and `(0,pq,ikq)`.
Both are retained, and all five raw invariant tensor structures enter.

The smooth contraction is a polynomial of degree at most three in
u,Y. Its exact rapidity moments follow from

```text
integral exp(-pR cosh(theta)+ikR sinh(theta)) dtheta=2K0(lambda R).
```

Write A=-2R K1/lambda, B=2R^2 K2/lambda^2,
C=-2R^3 K3/lambda^3. In monomial order
`(1,u,Y,u^2,uY,Y^2,u^3,u^2Y,uY^2,Y^3)` the moments are

```text
[2K0, -Ap, -iAk, A+Bp^2, iBpk, -A-Bk^2,
 -3Bp-Cp^3, -i(Bk+Cp^2k), Bp+Cpk^2, i(3Bk+Ck^3)].
```

The direct interval -1<Z<1 uses the exact rational Jacobi finite-part
moments of the global batch. The reflected endpoint is separated from
the regular tail: on -2<=Z<-1 use w=-1-Z, its w^(-9/2) finite part,
and smooth factor P(-1-w)/(2+w)^(9/2). The Z<-2 tail is integrated in
`R=sqrt(1+e^2+4e)+v/(1-v)`, including Jacobian
`R/[e(1-v)^2]`. At v=1 exponential suppression dominates polynomial
and logarithmic tensor growth. This endpoint value alone does not make
a whole-halfline polynomial approximation numerically convergent.

The finite-part cosine transform and contractions use 40-digit arithmetic;
a separate 60-digit run checks arithmetic sensitivity. Ordinary tail
Gauss nodes and weights remain double precision and are independently
refined. Displayed precision is not a certified error interval.

## Different-Method Euclidean Check

At separated depths (1,e), integrate the complete smooth Euclidean TT
kernel against `q(e) exp(ip tau+ikY)`, with source gradient
`(q',ipq,ikq)`. Circular angular integration gives `2pi J0(lambda r)`;
parameter derivatives give the same monomial basis, independently of
the timelike finite-part procedure. Composite radial quadrature uses
panels [0,1,2,4,8,16,32,64] and a mapped infinite tail.

The tested continuation is `I_L=-W I_E` with
`W=(1,i,1,-1,i,1)` for the observation indices. The overall minus is
the observation-earlier ordering, not a sign fitted to the target.
Agreement at finite e tests the complete tensor contraction by a
different integration route. It does not by itself prove a general
contour deformation or the original region-labelled fold.

## Analytic Scope and Regulator Obstruction

The independent review claims, for fixed interior X and compact smooth
boundary tests, uniform distribution bounds

```text
C_X,zz/e = (2/pi) H_X[c_f] + O_D'(e(1+|log e|)),
C_X,zi = O_D'(e(1+|log e|)).
```

Its proof splits the merging-null-surface region from large invariant
separation and estimates holomorphic kernels before taking boundary
values. The exact advanced Poisson multiplier yields, with controlled
smooth-test seminorms,

```text
q_A=-pi j/(2e)+(pi e/8)(partial_u^2-partial_Y^2)j
    +O_C^m(e^3(1+|log e|)).
```

These bounds imply `R(e)=O(e(1+|log e|))` in that prescription, retaining
the mixed term until its weak limit is justified. The new proof is
subject to a separate adversarial audit; no external expert validation
or novelty assessment has occurred.

Crucially, at fixed imaginary contour width eta, a one-sided integral
of the smoothed scalar discontinuity instead has qtilde=O_eta(e^3).
Thus e*qtilde tends to zero, whereas e*q_A tends to -pi*j/2. The lost
endpoint contact prevents an arbitrary reversed or joint-limit claim.
Exact endpoint data and the contour's join terms must be preserved.

## What Remains Required

Smooth localization does not remove sharp Rindler edges, horizon/time
faces, corner currents, or infinite modular endpieces. The original
full-fold identity retains both the improved Einstein current and its
projector-source flux Q=L A, including the nonzero isolated join J.
The selected contribution with its surface term, the same-order
state/matter/counterterm/gravitational-entropy ledger, independently
challenged feasibility, and an unfitted bulk-sum comparison remain open.
No full-order-G, observational, new-physics or unification claim follows.
