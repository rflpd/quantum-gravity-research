# Continuum algebra and state protocol

September30,2026. New bounded batch under the unchanged quantum extension
goal. Preserve all earlier scripts, protocols, reports, and replay failures.

## Questions and exclusions

Establish a common bosonic Araki-Woods algebra, an increasing unital
finite-dimensional generating sequence, and a normalized physical vector
state for the same scalar local quench. These address the first hypothesis
of the conditional continuum transfer note. Separately derive a quantitative
normal-functional convergence bound for spectrally cut off states.

Do not identify normal-functional convergence with entropy convergence.
The state-relative L4 domain and identification of the continuum Hessian
remain separate obligations. Do not presume an uncut affiliated excitation
operator exists merely because its action on the reference vector exists.

## Sources and evidence

Archive versioned math-ph/0511030v2 and 1805.02050v1 using a new downloader
and source directory. Read Derezinski Theorems4 and40, and Hiai Theorem4.1.
Use the former's bosonic CCR representation, NOT free Araki-Woods factors
from free probability. Explicitly distinguish source theorems from our
application and construction. The operator argument is a written proof,
not something the numerical controls can certify.

## Analytic controls

For d=3/2 and 0<s<pi, define the normalized chiral density

```text
p_s(x)=|Gamma(d/2+i x)|^2 exp[(pi-2s)x]/Z_s,
Z_s=2 pi Gamma(d)/(2 sin s)^d.
```

The exact moment generating function is
M_s(theta)=[sin(s)/sin(s-theta/2)]^d for
-2(pi-s)<theta<2s. Chernoff choices theta=s and theta=-(pi-s)
give the two-sided tail bound

```text
E_s(T)=(2 cos(s/2))^d exp(-s T)
       +(2 sin(s/2))^d exp[-(pi-s)T].
```

Use physical settings (t,c)=(.5,.7),(1.5,.7),(.5,-.7), R=.08.
For T=2,5,10 divided by min(s_plus,s_minus), compare numerical univariate
tails to this analytic bound. This is a diagnostic of a derived estimate,
not a search, extrapolation, or fitted entropy prediction. Check complete
normalization at angles .07,.15,.25,.8,2.2 by positive/negative scaled
quadrature. Fixed SciPy quad epsabs=epsrel=2e-11, limit200; retain returned
error estimates. Normalization discrepancy must be below2e-9 and every
tail must lie below its Chernoff bound allowing2e-10 quadrature error.

Check the algebraic cutoff embedding A direct-sum lambda*I under rank
extension, multiplication, adjoints, and preservation of identity. These
are finite algebra controls, NOT independently thermalized physical modes.
Tests must reject invalid angles, cutoff ranks, nonfinite data, and numeric
replay drift. No new test_holographic* files: keep the old65-test scope.

## Reproducibility and stopping rule

New report records source receipts, code/protocol/dependency hashes, scope
flags, and all diagnostic values. Refuse overwrite. Canonical JSON roundtrip
before comparing. Numeric replay uses atol2e-10, rtol2e-10; booleans,
strings, integers, structure and hashes exact. Reject NaN/infinity and test
the actual serializer roundtrip before freezing. This is numerical replay,
not bitwise equality. Do not change a failing frozen report or tolerance.

End the batch with the written construction and actual verification status.
Even if all controls pass, full continuum entropy, novelty, external review,
and a unification theory are NOT thereby established. Next resolve L4
closure and the continuum Hessian identity, rather than more cutoff grids.
