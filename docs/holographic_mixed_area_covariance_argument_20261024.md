# Fixed-surface area and the affine mixture

2026-10-24. Prospective derivation, before the numerical pilot. This is a
conditional operator-accounting contribution, not a full gravitational
entropy result or a new physical law. It applies to the actual affine
vacuum/one-particle wavepacket family, not the pure double-trace source.

## Fixed observable first

At every fixed G choose both endpoint states in the same theory, and set
rho_p=(1-p)rho_v+p rho_1. Use the same regulated, state-independent
surface observable, gauge identification and dressing for both endpoints.
Every expectation of that fixed observable is affine in p. The October1
[energy consistency argument](holographic_mixture_energy_constraint_20261001.md)
already establishes this principle; this note applies it to the quadratic
metric contribution to area. It does not infer a particular fluctuation
diagram by subtracting a desired entropy coefficient.

An areal-gauge mean metric alone does not construct such a quantum
observable. The following calculation is conditional on a common
perturbative pullback of the regulated metric and area to X0. Separate
state-dependent gauge choices would invalidate the comparison. Its
individual entries are not claimed to be gauge-invariant observables.

For the symmetrized, point-split metric covariance, write mu_i=<g>_i and
Cov_i=<gg>_i,sym-mu_i mu_i. Linearity of the uncentered second moment gives

```
Cov_p=(1-p)Cov_v+p Cov_1
      +p(1-p)(mu_1-mu_v) tensor (mu_1-mu_v).
```

This follows at separated points before taking a coincidence limit.
The last term is a product of smooth mean differences. It has no new
coincident UV singularity. The two endpoint covariances, their
renormalization and their gravitational dressing are not computed here.
Graviton operator fluctuations can start at sqrt(G); this identity does
not assume all metric fluctuations are a matter-induced operator G h.

## Quadratic length term

On the background geodesic, g0_YY=1, and the state-dependent mean difference
is mu_1-mu_v=G h+O(G^2). For q=g_YY-1 the local length contribution is

```
sqrt(1+q)/(4G)=1/(4G)+q/(8G)-q^2/(32G)+... .
```

Consequently the between-endpoint covariance contributes

```
Delta S_between=-G p(1-p) Gamma_T+O(G^2),
Gamma_T=(1/32) integral_R h_YY(Y)^2 dY.
```

The p^2 G coefficient is +Gamma_T. The quadratic area of the mean metric
has p^2 G coefficient -Gamma_T. They cancel. A nonzero vacuum mean shift
adds a cross term linear in p and does not change this cancellation.
Endpoint connected covariances are affine by the identity above; they
are neither zero nor determined numerically by Gamma_T. Higher powers of
the metric operator can also contribute at order G when graviton
fluctuations are present; this calculation isolates only the q^2 piece.

More generally, the expectation of the COMPLETE fixed area observable
(including any fixed local operator counterterms) has zero p^2
coefficient, if the common observable exists. This stronger statement
follows from affinity, not from declaring the quadratic calculation a
complete perturbative area expansion. It does not make bulk entropy
affine. The surface chosen by extremization depends on p and is a
different observable; the preceding conditional QES shape term remains
separate. A p-dependent algebra identification also needs explicit
transport before using this fixed-operator statement.

## Actual source and integral

Use the already checked metric constraints, D=3/2, minimal m^2=-3/4,
alpha=pi/4, C=csc(alpha), B=cot(alpha), t=0. T denotes the Euclidean
preparation gap, not temperature. T=1,2,3,4 are finite coherent radial
wavepackets; T=0 is only a program label for the exact primary control.

```
r^2=sinh(Y)^2+B^2 cosh(Y)^2,
A=1+r^2=C^2 cosh(Y)^2,
e^r=C^2 cosh(Y)sinh(Y)/r,
h_YY=(-a/A^2)(e^r)^2=-a tanh(Y)^2/r^2,
a(r)=-16pi integral_0^r s T_tt(s)/(1+s^2) ds.
```

No second mean metric is solved. The existing coherent mode source and
radial stress retain interference. The independent compact measure
sech(Y)=cos(theta), 0<=theta<pi/2 gives

```
h_YY=-a sin(theta)^2 cos(theta)^2/(C^2-cos(theta)^2),
Gamma_T=(1/16) integral_0^(pi/2) h_YY^2/cos(theta) dtheta.
```

Here h=O(exp(-2|Y|)), so the proper-length squared integrand decays as
exp(-4|Y|). For any established bound |a|<=A_T, the omitted |Y|>L
contribution is at most A_T^2 exp(-4L)/(4 B^4). No numerically estimated
A_T is promoted to a rigorous bound. The compact integral needs no
finite-Y truncation. Quadrature comparisons are evidence, not certified
infinite-mode error bounds.

The exact primary has Q=C cosh(Y), a=-12+12/Q and

```
h_YY=12(Q^2-C^2)/(Q^3(Q+1)).
```

An independent reviewer is deriving its integrated closed expression;
the primary metric formula is already known from the preceding metric
review. It is a control, not a newly discovered metric.

## Finite two-branch diagnostic

As a functional check only, let x=G h, A=sqrt(1+x),
M=1-p+p A and Bp=sqrt(1+p x). Exact rationalization gives

```
M-Bp=-p(1-p)x^2/[(A+1)^2(M+Bp)],
(M-Bp)/(4G)=-G p(1-p)h^2/[4(A+1)^2(M+Bp)].
```

This has the predicted small-G coefficient without catastrophic
subtraction. The two deterministic metric branches are a functional
diagnostic, NOT finite-G solutions of the quantum Einstein constraints.
They do not set the real endpoint quantum covariance or second metric
to zero. No replica, QES or missing-entropy target is used as input.

Primary context: Engelhardt and Wall, arXiv:1408.3203v3, section2.2,
https://arxiv.org/html/1408.3203v3 . Their operator/gauge qualifications
motivate retaining these premises, not asserting a constructed area
operator. Local archived source:
data/derived/holographic-quantum-static-v1/1408.3203v3.txt.
