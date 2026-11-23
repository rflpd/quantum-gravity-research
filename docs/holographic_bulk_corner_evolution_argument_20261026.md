# Retained corner model: a nonzero square-root front

26 October2026. Parent proof candidate for the specific leading model
IR8. The full metric has the justified initial radial data from the
previous interval. This note does NOT assert that a model-front coefficient
has already been transferred to the complete reflecting cap.

## 1. Fix the model and its initial data

Normalize the nonzero source coefficient u0=3kappa A to one and use
f=(a,v,u), representing (A_TT,V_T,U) with T_b=-U and b=V_x=0.
The reduced equation and its data are

```text
(1-r^2)f''+(3r I+B)f'+(C-3I)f=0,
B=[[0,2,0],[2,0,3],[0,4,0]], C=diag(0,3,4),
f(0)=(0,0,1), f'(0)=0, r=T/z.                          (CE1)
```

These are the forced order-z^3 initial coefficients of the original
metric, with slower tangential variation frozen. The term is tracefree.
It is not an arbitrary incoming packet and is not a sourced mean metric
continued as a homogeneous field. The question here is its unique
analytic solution on |r|<1, before choosing a continuation across r=1.

## 2. Exact recurrence and signs

For f=sum f_n r^n, the exact recurrence is

```text
f_(n+2)=[((n^2-4n+3)I-C)f_n]/[(n+2)(n+1)]
                                      -B f_(n+1)/(n+2). (CE2)
```

The first nonzero coefficients are

```text
f_2=(0,0,-1/2), f_3=(0,1/2,0),
f_4=(-1/4,0,-7/24), f_5=(0,1/5,0),
f_6=(-11/120,0,-89/720).                               (CE3)
```

The parity is a,u even and v odd. Moreover

```text
a_(2n)<0 for2n>=4,
u_(2n)<0 for2n>=2,
v_(2n+1)>0 for2n+1>=3.                                (CE4)
```

After the explicitly checked low orders, induction is immediate from
CE2: the diagonal coefficients n^2-4n+3-C are positive for n>=5,
and every nonzero entry of B is positive. Even coefficient vectors
have negative a,u entries and odd ones a positive v entry. Thus both
terms in the recurrence retain the stated signs. No numerical fit is
used to establish these signs.

## 3. All candidate singular branches and the parity at both fronts

The only finite singular points of the rational ODE are r=+1 and r=-1.
They are regular singular. At r=1, put s=1-r. The indicial polynomial is

```text
det[p(2p I-5I-B)]=p^3(2p-1)(2p-5)(2p-9).              (CE5)
```

The three p=0 modes are analytic: the zero eigenspace in the first-order
Fuchsian system is semisimple, and every positive INTEGER Taylor step
has an invertible indicial matrix. The other branches have leading
p=1/2,5/2,9/2, with B eigenvectors respectively

```text
e_-=(1/2,-1,1), e_0=(-3/2,0,1), e_+=(1/2,1,1).         (CE6)
```

Integer differences between these half-integer exponents can create
logs at higher powers. If all lower branches are absent, the first
remaining branch still has its displayed pure leading eigenvector;
its logarithmic descendants do not change that leading sign test.
Parity gives f(-r)=S f(r), S=diag(1,-1,1), so the two fronts have
correlated coefficients, not independent constants that can cancel
the allowed even/odd Taylor subsequences.

## 4. Sign exclusion proves a positive square-root coefficient

The coefficient-transfer formula for a noninteger p is

```text
[r^n](1-r)^p ~ n^(-p-1)/Gamma(-p).                     (CE7)
```

It follows directly from its exact binomial/gamma coefficient and the
gamma ratio asymptotic. Apply it to both fronts on a slit neighborhood
of the unit circle. Such continuation is available because the ODE
has no other finite singularities. Local analytic parts do not supply
the leading algebraic coefficient tail. The two fronts double each
allowed parity subsequence.

Suppose first that the p=1/2 coefficient vanished. If p=5/2 were the
first nonanalytic branch, e_0 would force opposite eventual signs in
the even a and u coefficients, contrary to CE4. If p=9/2 were first,
e_+ would force the SAME eventual sign in the allowed a,u,v subsequences,
again contrary to CE4. Resonant logs of strictly higher powers cannot
reverse either leading asymptotic contradiction.

If every half-integer branch vanished, parity would make the solution
analytic at BOTH fronts and hence entire. Infinity is regular singular;
the possible growth powers are2+/-sqrt(1+C_j), with maximum2+sqrt(5)<5,
up to logarithms. Cauchy's estimate would then make every component a
polynomial of degree at most4. But v_5=1/5. This excludes the last case.

Consequently the normalized model has

```text
f(r)=f_an(r)+c_* e_- sqrt(1-r)+higher nonanalytic powers,
c_*>0, as r tends to1 from below.                     (CE8)
```

Nonvanishing follows from the exclusions; positivity follows from CE4
and Gamma(-1/2)<0. This is a sign/analyticity proof, not inference from
fitting a few near-front samples. A finite recurrence diagnostic suggests
c_* approximately2.702, but no certified numerical value is claimed.

The external analytic tool is standard: [Flajolet--Odlyzko, 1990](https://algo.inria.fr/flajolet/Publications/FlOd90b.pdf)
gives transfer from local powers to Taylor coefficients and explains
the finite-multiple-singularity contour extension. The gamma ratio is
[DLMF5.11.12](https://dlmf.nist.gov/5.11.E12). The new application here is
the specific recurrence, parity and sign exclusion for CE1. No claim
of novelty beyond this project calculation is made.

## 5. What the model does and does not tell the physical calculation

The model field is bounded as r approaches1 from below. Its first
derivative has a nonzero (1-r)^(-1/2) term, so its squared derivative
has a logarithmically nonintegrable transverse-front integral. Thus
bounded-field or finite local Lq pairings and failure of a positive
first-derivative energy can coexist in THIS model.

This does not prove that the actual cap has that singularity. The
model-to-full remainder, tangential variation, original source weights,
reflecting continuation for r>1 and its tail must all be controlled.
The analytic continuation above is used for coefficient analysis;
choosing one complex bank alone is not a real reflecting Cauchy solution.
The action review must specify the physical continuation obligation,
and the domain review must test whether TD8 can be justified without
an unnecessarily strong global first-derivative norm.

Inputs: [actual initial radial result](holographic_bulk_initial_radial_results_20261026.md),
[IR8](holographic_bulk_initial_radial_argument_20261026.md),
[original tail criterion](holographic_bulk_tensor_energy_domain_review_20261026.md).
