# Sharp Mode Cutoff Causal Artifact Hypothesis

September 30, 2026. Written while the 1200-mode two-probe job is still
running, before its detector-response report exists. This is a separate
pre-result falsifier, not a change to the frozen qualification gates.

## Leading Prediction

For opposite high-energy channels, let
`B_j(delta)=integral b_j(x)/X(x) exp(i delta x) dx`, `X=1+exp(2x)`.
With Omega=E+E', delta=E-E', the leading cross spectral measure including
two Wick contractions, two opposite channels and the Jacobian is

```text
K_AB(Omega,delta) = (Omega^2-delta^2) Re[B_A(delta) B_B(delta)*]
                   /(32 pi^2 Z_A Z_B).
```

For G=gA+gB and finite d=gA-gB, the ordered half-line kernel has
`T_G(Omega +/- d/2) = -i F_G(0)/Omega + O(Omega^-2)`.
Here `F_G(0)=integral a(t0+s)^2 cos(G s) ds`. The disjoint spatial
supports imply zero zeroth and second Fourier moments of the cross
product, but NOT a zero absolute-first moment:

```text
integral Re(B_A B_B*) ddelta = 0
integral delta^2 Re(B_A B_B*) ddelta = 0
integral |delta| Re(B_A B_B*) ddelta = -2 D
D = integral dx dy b_A(x)b_B(y) / [X(x)X(y)(x-y)^2] > 0.
```

The last identity follows from the distributional inverse transform of
|delta| away from x=y; supports are strictly disjoint so that kernel has
no diagonal singularity in this integral. For the square E,E'<Lambda,
the Omega integral at fixed |delta|=r is

```text
integral[r,2Lambda-r] (Omega^2-r^2)/Omega dOmega
 = 2Lambda^2 - 2Lambda r - r^2 log((2Lambda-r)/r).
```

Consequently the leading square-cutoff artifact predicts

```text
exp[-i G t0] M_T(Lambda) = i Lambda F_G(0) D/(4 pi^2 Z_A Z_B)
                         + subleading terms.
```

The exact local continuum cross commutator vanishes on these supports.
The expression above is a prediction about a nonlocal sharp regulator
and a nonuniform limit of the time-ordered composite calculation, not
a physical signal between the probes. It does not demonstrate a UV
divergence of the properly defined local observable. Do not subtract
this slope ad hoc and declare the remaining number physical.

Pre-result spatial Gauss64/96 integration gives D=0.4097015285263,
Z_A=0.4601751292478, Z_B=0.7384311689316. Predicted imaginary slopes:

| G | Slope |
| --- | ---: |
| 0 | 0.171819464991864 |
| 16 | 0.138205163219720 |
| 24 | 0.103289947119739 |
| 32 | 0.0655129828160114 |
| 64 | -0.0105641214929586 |

## Independent Challenges

Use spatial Gauss64/96 and verify D convergence<1e-10 relative. Check the
absolute-first Fourier moment independently using delta panels of width16
over0..3200, Gauss16/24 per panel, spatial transforms Gauss384/512.
Require agreement with -2D to1e-7 relative, retaining failures. Check the
finite-Omega antiderivative symbolically and the channel/Wick/Jacobian
coefficient. These are leading-approximation controls only.

Once the main report exists, compare the phase-removed imaginary M_T
finite difference between Lambda256 and320 with the predicted slope for
all five gap pairs. Frozen prediction tolerance: relative2%. Also report
the128..192 and192..256 slopes, not just the last comparison. Do not
change the gate if the hypothesis fails. No fitted coefficients.

Record independent leading Fourier/quadrature checks, the exact report
hash, all comparisons and a deterministic replay. Even agreement does
not supply an exact/string remainder certificate or a novel physics claim.
The motivation is the established spectral-cutoff caution in Ng et al.,
1805.01096v2; the explicit square-cutoff coefficient is derived here for
our retained receiver. Novelty beyond that local application is unassessed.
