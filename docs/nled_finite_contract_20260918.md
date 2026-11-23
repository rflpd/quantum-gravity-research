# Frozen finite gravitational response check

Previous goal turn: PROGRESS. The complete local quartic logarithm passed;
the broad discovery goal remains ACTIVE. This batch tests the previously
UNVERIFIED finite gg coefficient, not the complete EFT or a new theory.

## Definition and horizon derivation

Keep the previous canonical ell2 type-I magnetic basis, fixed ADM M,Q,
classical Rplus=1 and 0<eta<1. Let f=f0+epsilon df, with
f0=(1-1/r)(1-eta/r), df=-a eta/(5r^6). The first-order horizon shift is
dh=-df(1)/f0'(1)=a eta/[5(1-eta)]. Work strictly away from extremality.

The exact regular RN matrix is P=r^3 I-T r^2/4+eta T/4-eta^2 I/r,
T=[[0,4sqrt(eta)],[4sqrt(eta),3(1+eta)]]. The pure gravitational column
p=P[:,0] is (r^3-eta^2/r, -sqrt(eta)(r^2-eta)). Its first-order change y
satisfies

```text
(f0 y')'-V0 y=S, S=dV p-(df p')'
V0=6I/r^2+[[-3mu,4sqrt(eta)],[4sqrt(eta),0]]/r^3+4eta I/r^4
dV = previous verified two-invariant potential variation.
```

For a simple horizon, the regular solution has a Taylor expansion in
r-rh(epsilon) whose coefficients vary smoothly with epsilon. Its fixed-r
derivative y is finite with finite y'. Choose the irrelevant regular
homogeneous normalization y(1)=0. Then y'(1)=S(1)/f0'(1). This does NOT
hold the true horizon fixed: choose full horizon amplitude p(rh(epsilon)),
so its epsilon derivative is dh p'(1). Differentiating the exact horizon
slope V(epsilon,rh)p(rh)/f'(epsilon,rh), and converting back to fixed r,
gives y'(1)=dk/d(epsilon)-dh p''(1). The differentiated RN equation
2f0' p''+f0''p'=V0'p+V0p' proves this equals S(1)/f0'(1).
Test that moving-horizon relation numerically using the full potential,
exact perturbed root and Richardson central differences.

The Wronskian W=p^T f0 y'-p'^T f0 y has W(1)=0. Integration by parts gives

```text
G=p^T dV p+df p'^T p', B=p^T df p'
W'=G-B'
-5Kgg=integral_1^infinity G dr+B(1).
```

All gg terms in G fall at least as r^-2; B(infinity)=0. Regular RN
homogeneous additions have zero W and no r^-2 master coefficient. Thus
normalizing away induced growing gravitational/electric sources does not
change this first-order Kgg. The candidate is

```text
Kgg=-eta/25*[a(60-50eta+18eta^2)-b(120-80eta+24eta^2)]
Kgg_Dirac=a eta(150-90eta+24eta^2)/25
B(1)=-a eta(3+2eta-4eta^2-eta^4)/5.
```

These are frozen candidates, not assumed results. Verify exact Laurent
integration with Fraction arithmetic and a separate full-potential
amplitude-derivative quadrature from1 to infinity. Deliberately dropping
B(1) must disagree for every nonzero a in the frozen nonextremal grid.

## Independent radial test

Build a regular y series through order6 using the inhomogeneous equation.
At each power m, the new coefficient is divided by (m+1)^2 f0'(1).
Run DOP853 and Radau from offsets0.001 and0.0001; rtol2e-12,
atol2e-14, max_step0.1. Read r=3,6,10, using

```text
Kgg(R)=-[W(R)+B(R)+integral_R^infinity G dr]/5.
```

Include a negative control omitting the tail. Do not fit a tiny decaying
remainder after subtracting a growing source. The Wronskian still has
cancellation: retain its subtraction scale and machine-roundoff proxy;
the fixed absolute acceptance tolerance is1e-8. These numerical residuals
are diagnostics, not rigorous physical error bounds.

## Metric and source convention

Static reconstruction is H=f(r u)'. For normalized pure gravitational
source, H0=4f0 r^3. The direct background variation df(r u0)' begins
at r^-3, so the gg decaying harmonic at r^-2 is -Kgg. An induced regular
electric-source solution has u=-sqrt(eta)(r^2-eta) and contributes
sqrt(eta)eta^2/r^2 to H; this must be subtracted with its entire RN source
branch, not misidentified as response. The resulting fixed-basis harmonic
response/source ratio is -Kgg/4 (or -Rplus^5 Kgg/4 with dimensions).
This is NOT a completed gauge/worldline/contact-term matching or a
scheme-independent observable. A zero gg log alone does not prove that.

At formal eta1, beta0 and alpha=16e^4 c2 give Kgg=-448e^4c2/(25kappa^2 rh^2),
the gg entry of retained2602.00349v2 AppE E.9. Check three nonunit parameter
sets algebraically, but label this a FORMAL coefficient-limit calibration,
not a controlled fixed-M,Q extremal solution. The source explicitly
distinguishes finite scheme-dependent matrices from its symmetric beta
matrix. Do not promote this check to physical extremal validity.

## Bounded execution

sqrt(eta)=1/4,1/2,3/4; five couplings Maxwell, S-only, dual-only, quartic
Born-Infeld and Dirac, with a/b from config. Fifteen independent workers
maximum, one native thread each;60 radial integrations total.60-digit
quadrature and moving-horizon checks with tolerance1e-22. Primary and
separate scientific replay each600seconds,10MB derived, zero new sources,
100GiB reserve. Keep failures. Unit tests include fresh holdouts and do
not substitute for replay. No paid work, installs, author-code execution,
observation downloads, outreach, deletion or QNM solves. Complete EFT
remainder, lifetime, observability and novelty remain unknown/unclaimed.
