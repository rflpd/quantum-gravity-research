# Entanglement and Two Sided Black Hole Correlations

First executed batch under the [revised goal](holographic_information_goal_20260930.md).
Classification: known holographic benchmark and restricted counterexamples,
not a new theory, new compactification, observed signal, or many-worlds test.

## Result and Decision

The 32 frozen BTZ settings pass their finite-cutoff, image-sum and time-sign
checks. Eight finite quantum-state fixtures and four direct geodesic-integral
checks pass. Eight focused holographic unit tests pass. A separate 60-digit
arithmetic audit checks every setting and bounds the omitted image tail.

Two overly restrictive reconstruction rules fail:

- One-sided density matrices, including their full entropy spectra, do not
  fix cross-boundary correlations or a distance anchored to specified times
  on both boundaries. Relative phases matter.
- Taking minus the logarithm of a full image-summed correlation and dividing
  by operator dimension does not always yield one common geodesic distance.
  Multiple winding paths already produce dimension dependence in known GR.

These are not newly discovered facts. They prevent false discoveries in the
next calculation. The second failure is quantitatively important in our
selected control: a shortest-path-only correlation is 20.2149% below the
image-summed result for beta=3, d=2, time sum=6, and zero angular separation.
This percentage measures an approximation error, not a deviation from GR.

## State and Geometry Conventions

The archived primary reference is Maldacena,
[hep-th/0106112v6](https://arxiv.org/abs/hep-th/0106112v6), equations 2.3,
2.4 and 2.6. The source supplies the thermofield state and the opposite-side
free-probe image sum at a fixed semiclassical saddle. Its notation has
holomorphic weights (Delta,Delta); our total dimension is d=2*Delta.
We do not rederive the holographic dictionary or finite-central-charge theory.

AdS radius ell=1; horizon radius k=2*pi/beta; angular period 2*pi. Both
boundary clocks point toward their respective futures, so the relevant
time is tau=tL+tR. The boost symmetry instead shifts tL and tR oppositely.
The BTZ metric is

```
ds^2 = -(r^2-k^2) dt^2 + dr^2/(r^2-k^2) + r^2 dphi^2.
```

For a time-shifted thermofield purification, elementary partial tracing gives

```
|Psi(tau)> = sum_n sqrt(p_n) exp(-i E_n tau) |n>_L |n>_R
p_n = exp(-beta E_n)/Z
rho_L = rho_R = diag(p_n)
S_L = -sum_n p_n log(p_n), independent of tau.
```

The finite-state fixture has four energy levels per side, energies
{0,1,sqrt(2),sqrt(5)}. It imports the Hilbert space and Born rule; it is not
a finite approximation to the CFT dynamics. With X and Y the Pauli matrices
in the first two levels, extended by zero elsewhere,

```
<X_L X_R> = 2 sqrt(p_0 p_1) cos(tau)
<X_L Y_R> = -2 sqrt(p_0 p_1) sin(tau).
```

The incoherent mixture sum_n p_n |nn><nn| has the same marginals and zero
for both these correlations. Operators acting on different copies commute.
Changing a joint correlation is not sending a signal between the copies.
Nor does distinguishing these two density operators distinguish Everett's
interpretation from other interpretations with the same quantum predictions.

## Direct Geometric Check

Embed the two exteriors in R^(2,2), metric diag(-1,-1,+1,+1). At radial
ratio R=r/k, A=sqrt(R^2-1), use

```
P_R = (A sinh(k tR), R cosh(k phiR), +A cosh(k tR), R sinh(k phiR))
P_L = (A sinh(k tL), R cosh(k phiL), -A cosh(k tL), R sinh(k phiL)).
```

The induced metric matches the BTZ metric, including dr rather than dR.
For angular difference a, the invariant separation is

```
Z = -P_L . P_R = R^2 cosh(k a) + (R^2-1) cosh(k tau)
L_R = acosh(Z)
Delta L = lim_R [L_R(tau,a)-L_R(0,a)]
        = log[(cosh(k tau)+cosh(k a))/(1+cosh(k a))].
```

At a=0 this reduces to 2 log(cosh(pi*tau/beta)). Direct integration of
the spacelike embedding path checks its proper length, not just its endpoint
formula. This is a separate geometric implementation check, not independent
evidence for holography. We compare boundary-anchored observables; these
states do not establish inequivalent unanchored BTZ spacetimes.

## Correlations and the Failed Single Distance Rule

With the overall operator normalization cancelled by the tau=0 ratio,

```
C_d(tau,a) = sum_n [cosh(k tau)+cosh(k(a+2*pi*n))]^(-d)
R_d(tau,a) = C_d(tau,a)/C_d(0,a)
L_eff(d) = -log(R_d)/d.
```

For n=0 alone, L_eff=Delta L exactly in this boundary expression. It is
not generally equal when all images are retained. This algebraic check at
d=2 is not a claim that a large-mass geodesic approximation is exact for
every light bulk field. The independently integrated lengths have a finite
cutoff; only their asymptotic difference enters this comparison.

At beta=3, tau=6, a=0:

| Quantity | Value |
| --- | --- |
| Zero-winding Delta L | 11.180083227911833 |
| Full-sum L_eff at d=2 | 11.067166648818263 |
| Full-sum L_eff at d=5 | 11.177811328444010 |
| Difference between inferred lengths | 0.110644679625747 |
| Relative correlation error omitting windings, d=2 | 0.202148794496755 |
| Relative correlation error omitting windings, d=5 | 0.011295221858474 |

No coupling or physical parameter was fitted to create these differences.
They arise from the fixed image sum. The full finite-c unitary theory,
other thermal saddles and late-time completion are not calculated here.

## Verification and Provenance

The initial execution failed before writing a report because a NumPy boolean
was not JSON serializable. Explicit conversion fixed the reporting bug; the
entire batch was rerun. No threshold was changed. The saved report then
replayed exactly, including source, protocol and code hashes.

- Maximum one-sided density-matrix error: 5.552e-17.
- Maximum direct length-integral discrepancy: 1.688e-13.
- Maximum induced-metric scaled discrepancy: 3.443e-15.
- Maximum finite-cutoff error at R=256: 1.489e-5, below frozen 1e-4.
- Separate 60-digit correlation discrepancy: 8.606e-15 relative.
- Separate finite-cutoff arithmetic discrepancy: 4.439e-15 absolute.
- Analytic relative tail bound beyond image8: at most 2.747e-91.

The tail bound uses positivity, cosh(x)>=exp(|x|)/2 and a geometric series;
it is not inferred from matching two floating-point sums. The audit uses
mpmath and the scalar separation invariant, without importing the original
NumPy calculation. It independently checks arithmetic and coverage, not
the physical assumptions or the author's result.

```
OPENBLAS_NUM_THREADS=1 python3 scripts/holographic_btz_information_control.py --verify
OPENBLAS_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_btz_information_control.py -v
```

The audit receipt is retained at
`data/derived/holographic-btz-information-v1/arithmetic_audit_20260930.json`.
Its script refuses to overwrite it; its `run()` function can recompute an
audit without writing. The source acquisition flag only downloads if absent.

Report SHA256:
`e365aeacae8e137fab14b3403f9580be38a6cdfe082d892713906aa881352b87`.
Source PDF SHA256:
`c0901190ff90aad5db0c3466f0713940b88014700463f6863dfbed41dc939ddb`.
Audit SHA256:
`2b42f2da4a31f2e8356f9b78ec69403d9e75a62c2661699ec25782ae6e8cfcb1`.

## Next Question

Stop refining this benchmark. The next candidate is a consistency condition
on phase-deformed thermal purifications: which changes preserve a regular
semiclassical horizon, and which require a different bulk description?
Before implementing a deformation, source a precise horizon-regularity or
correlator criterion, specify its observable and approximation regime, and
keep ordinary relative time shifts as an allowed control. A phase change
must not be mislabeled a new gravitational law or a physical singularity
caused merely by changing boundary anchoring. Arbitrary phase-deformed
finite-level states cannot settle horizon regularity.

This question connects the user's emphasis on multiple quantum branches to
state coherence without assuming many-worlds, identifying branches with
spacetimes, or inventing a new interaction. A distinct, challenged research
contribution remains outstanding; the revised goal is not complete.
