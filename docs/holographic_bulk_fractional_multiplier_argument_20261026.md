# The fractional scalar multiplier required by the cascade

2026-10-26. This proves the previously open SC8 on the specified
Friedrichs scalar graph spaces. It does not identify the original full
cap with its fully peeled homogeneous remainder, or estimate the
double-divergence of the repaired forcing in an unjustified L2 norm.

## FM1. Operators and the scalar weighted input

On L2(R_x times R_+_z,dx dz) let

```text
L_nu=-d_z^2+(nu^2-1/4)/z^2,
K_nu=-d_x^2+L_nu, B_nu=1+K_nu,
H_nu^s=D(B_nu^(s/2)), s>=0,
H_nu^(-s)=(H_nu^s)' in the common L2 pairing.
```

Use Friedrichs realizations throughout. The indices needed here are
nu=sqrt(5), its partner nu+1, and target mu=2; all exceed one. The
scalar Hankel transform with kernel sqrt(z rho)J_nu(z rho) is unitary,
self-inverse and diagonalizes L_nu by rho^2. The following input is
the scalar Pitt inequality, after unitary conversion from its weighted
Hankel measure and application to the inverse transform:

```text
||z^-s u||_2 <= C_nu(s)||L_nu^(s/2)u||_2
             <= C_nu(s)||B_nu^(s/2)u||_2,
C_nu(s)=2^-s Gamma((nu+1-s)/2)/Gamma((nu+1+s)/2),
                         0<=s<nu+1.                 (FM1)
```

The primary source is [Gorbachev--Ivanov--Tikhonov, Theorem2.1](https://arxiv.org/html/1505.02958#S2),
also equation1.4 and page3 of the
[archived PDF](../data/derived/holographic-fractional-multiplier-20261026/1505.02958.pdf).
The transform normalization and the strict exponent range were checked
in the full paper. Fourier transformation in x and joint spectral
calculus give the second inequality uniformly in spatial frequency.
The theorem extends from its dense transform core by closure.
The new graph-space conclusion below is derived here, not attributed
to the paper as a quoted theorem.

## FM2. Closed first-order intertwiner

Define A_nu=d_z-(nu+1/2)/z with its closed graph realization. Its
formal adjoint on the interior core is -d_z-(nu+1/2)/z. Exact identities
are

```text
A_nu^* A_nu=L_nu, A_nu A_nu^*=L_(nu+1),
A_nu B_nu=B_(nu+1)A_nu,
||A_nu B_nu^(-1/2)||_(2->2)<=1.                       (FM2)
```

These are not just formal differential equalities. On the Hankel
eigenfunctions the Bessel recurrence gives

```text
A_nu[sqrt(z rho)J_nu(z rho)]
                       =-rho sqrt(z rho)J_(nu+1)(z rho).
```

Thus A_nu is unitarily the multiplier -rho between the two Hankel
realizations. The identities, fractional functional-calculus
intertwining and contraction in FM2 follow on their closed domains,
including the additional commuting Fourier variable x. No normalizable
zero mode or different boundary extension is inserted.

## FM3. Weighted first derivatives at a fixed total order

Fix0<sigma<sqrt(5)-2 and put nu=sqrt(5), mu=2, t=3+sigma.
Then t<nu+1 and t-1<nu+2. Write u=B_nu^(-t/2)g. FM1--FM2 give

```text
||z^-t u||_2 <=C_nu(t)||g||_2,
||z^(1-t)A_nu u||_2 <=C_(nu+1)(t-1)||g||_2,
||z^(1-t)d_x u||_2 <=C_nu(t-1)||g||_2,
||z^(1-t)u||_2 <=C_nu(t-1)||g||_2.                    (FM3)
```

For the second line, move B_(nu+1)^((t-1)/2) through A_nu, leaving
A_nu B_nu^-1/2. For the third, d_x commutes with B_nu and has multiplier
bounded by B_nu^1/2. The last line uses B_nu>=1. These checks include
low spatial frequency; no inverse of K_nu at zero is used.

For real y, set h_y=z^(1-t+iy)u. Its radial derivative is exactly

```text
d_z h_y=z^(1-t+iy)A_nu u
                +(nu+3/2-t+iy)z^(-t+iy)u.             (FM4)
```

The target form identity

```text
||B_mu^1/2 h||_2^2=||h||_2^2+||d_x h||_2^2+||d_z h||_2^2
                                 +(mu^2-1/4)||h/z||_2^2
```

and FM3 imply ||B_mu^1/2 h_y||_2 <=C(1+|y|)||g||_2.
Both h_y' and h_y/z are controlled, so h_y has the target Friedrichs
form trace. This is the additional positive-derivative estimate missing
from a weighted L2 application of Pitt alone.

## FM4. Interpolation and removal of temporary cutoffs

Consider the analytic family in the strip0<=Re zeta<=1,

```text
T_zeta=B_mu^(zeta/2) z^(-t+zeta) B_nu^(-t/2).          (FM5)
```

On Re zeta=0 the left imaginary power is unitary, as is multiplication
by z^iy, leaving the first line of FM3. On Re zeta=1 the left imaginary
power is again unitary and FM4 bounds the target form norm by
C(1+|y|). Imaginary powers are defined using the positive operators
B>=1, so there is no branch or zero-frequency ambiguity.

For a fully bounded regularization insert a smooth radial cutoff
chi_(epsilon,R) supported in epsilon<z<2R, equal to one on2epsilon<z<R,
with |d_z chi|<=C/z, and a target spectral projection1_[1,M](B_mu).
The cutoff is independent of zeta. Its derivative adds only a constant
multiple of the first FM3 term, so both endpoint estimates are uniform
in epsilon,R,M. With these insertions matrix elements are analytic and
the usual three-lines argument applies to exp(zeta^2)T_zeta: the
Gaussian factor controls the polynomial endpoint growth. Evaluating at
zeta=sigma gives a constant independent of the cutoffs.

First remove the target spectral projection using monotone spectral
norms. Next let epsilon decrease to zero and R increase to infinity.
The cutoff values converge strongly in L2 to z^-3u, by FM1 with s=3.
Their uniformly bounded H_mu^sigma graph norms have weakly convergent
subsequences, and the closed graph identifies the limit with that same
multiplied function. This supplies the full-domain estimate

```text
||z^-3 u||_(H_2^sigma)
                  <=C_sigma ||u||_(H_sqrt5^(3+sigma)),
                         0<sigma<sqrt(5)-2.           (FM6)
```

Thus SC8 is proved in its previously specified open range. No endpoint
or sharp value of C_sigma is claimed. The fast-root test gives the
same strict margin: z^(sqrt(5)+1/2) becomes z^(sqrt(5)-5/2), whose
fractional regularity cannot be inferred at sigma=sqrt(5)-2. The proof
also shows why scalar boundary domains and the total weighted order
matter; an interpolation between unrelated free boundary conditions
would not establish FM6.

## FM5. The companion dual multiplier

The subsequent tensor rows need a different, negative-order map.
For0<sigma<sqrt(5)-2, FM1 gives weights2+sigma<3 for index2 and
1-sigma<2 for index1. Pairing against v in H_1^(1-sigma),

```text
|<z^-3u,v>| <=||z^(-2-sigma)u||_2 ||z^(-1+sigma)v||_2
             <=C ||u||_(H_2^(2+sigma))||v||_(H_1^(1-sigma)).
```

Therefore

```text
z^-3:H_2^(2+sigma)->H_1^(-1+sigma) is bounded.          (FM7)
```

This is the ordinary common L2 dual pairing, with the same Friedrichs
scales. It does not require the differentiated physical forcing to be
an L2 tensor. The exact weak source functional from the preceding
domain review remains necessary for that separate inhomogeneous step.

## Scope

The [preceding scalar-cascade checkpoint](holographic_bulk_scalar_cascade_results_20261026.md)
fixes the source, induced scalar traces, common-core compatibility and
initial graph norms. FM6--FM7 address its specific multiplication gaps.
Applying them to the fully peeled HOMOGENEOUS remainder requires the
complete compatible Cauchy norm ledger and time/spacetime estimates.
Applying them to the FULL original cap additionally requires every
retained lift and the differentiated repaired forcing, including its
contacts. Neither state matching, selected modular-Witten entropy nor
new physics follows just from this lemma.
