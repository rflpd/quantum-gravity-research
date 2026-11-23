# Noncommuting remainder result and continuum gap

September30,2026. This batch advances the approved entropy-control question
from a commuting toy to a working noncommuting finite-matrix bound. It does
not prove the bound required for the physical continuum wedge, establish
novelty, or complete the active goal.

## Mathematical progress

The [frozen derivation](quantum_cubic_remainder_protocol_20260930.md) gives

```text
|D(sigma+delta||sigma)-D2| <= J(a) M3_sigma(delta),
M3_sigma(delta)=integral_0^infinity
 Tr| (sigma+s I)^(-1/2) delta (sigma+s I)^(-1/2) |^3 ds,
J(a)=integral_0^1 (1-t)^2/(1-a t)^2 dt <=1,
delta >= -a sigma, 0<=a<=1.
```

Assumptions: finite-dimensional faithful normalized sigma, Hermitian
traceless delta, and positive semidefinite sigma+delta. The derivation
uses the third derivative of relative entropy, a contraction comparison
of resolvents, the Schatten ideal inequality, and Taylor's integral
remainder. It does not require an upper relative-operator bound. Singular
endpoint rho is handled by a limit from t<1, not by differentiating at a
singular endpoint. It is a working proof by this agent using standard
tools; no external mathematical review or novelty determination occurred.

This is stronger for our purpose than merely stating a formal cubic
Taylor remainder: it identifies the precise weighted quantity that must
stay bounded as regulators are removed. It does NOT show that it does.
[Grace and Guha](https://arxiv.org/html/2106.05533v3), sectionIII, already
develop support-preserving quantum perturbation expansions; this work must
be compared to existing perturbation theory, not advertised as its invention.

## Tests and independent arithmetic

All8 calculation checks pass. Nine complex matrix controls in dimensions
2,3,5 verify the bound and signed third-derivative formula. The largest
relative discrepancy in the finite-difference derivative control is
1.028e-7. A commuting exact formula, unitary invariance, cubic homogeneity,
and a pure-state endpoint are checked separately. Fifteen entropy tests
and65 holographic tests pass in separate fresh invocations.

The same two-mode scalar algebra was checked at three radii and occupation
cutoffs4,6,8. Its fixed spectral amplitudes are arbitrary diagnostics, not
the physical continuum measure. For cutoff8:

| Radius | Omitted term | Weighted upper bound |
| --- | --- | --- |
| .08 | 2.128031934e-7 | 2.274325957e-7 |
| .04 | 4.209946244e-10 | 4.254470834e-10 |
| .02 | 8.209269630e-13 | 8.235522779e-13 |

The last row uses the separate80-digit reconstruction, not the original
double-precision subtraction. It reconstructs the state from real,
phase-free coefficients using the independently established phase
invariance. Calculations at60 and80 digits agree in all45 reported digits
of D, D2 and their difference for cutoffs4 and8. Double precision had
relative remainder errors1.008e-5 and6.342e-5 respectively, now measured
rather than assumed absent. No claim of arbitrary exact arithmetic is made.

At radius.08,cutoff8 the relative-operator norm is1.37653, outside the old
epsilon<1 hypothesis, yet the weighted bound encloses the observed error.
At radius.02 the bound is approximately0.32percent above the80-digit
remainder. This is a useful diagnostic, not an accuracy claim for a black
hole or the full scalar field.

The parent enclosure check had an absolute2e-11 numerical allowance,
larger than its smallest remainder. The separate high-precision audit
therefore explicitly checks that the two tiny remainders are strictly
below the reported bounds without that allowance. Adaptive quadrature
still supplies numerical estimates, not rigorous interval evaluations.
Analytic low/high resolvent-tail bounds are recorded separately.

## Replay failure retained

The original `quantum_cubic_remainder.py --verify` failed on two observed
runs. It demands bitwise serialized equality. An intermediate fresh
structured comparison was equal, while another serialized comparison
found eight changed numeric leaves in the cutoff6,radius.04 integral.
Representative values were:

```text
M3: 1.2728757931873495e-9 -> 1.27287579318735e-9
bound: 4.254470041321451e-10 -> 4.2544700413214527e-10
refinement: 2.220446049250313e-16 -> 0
quadrature error estimate: 9.785184640420816e-20 -> 9.785190823254967e-20
```

Observed error:

```text
File "/home/rfl/jwst/scripts/quantum_cubic_remainder.py", line 186, in <module>
    raise AssertionError('Cubic remainder replay differs')
AssertionError: Cubic remainder replay differs
```

The originating numerical-library cause was not isolated. Do not claim
that this is specifically a threading bug. Parent code, protocol and report
remain unchanged. A separate replay audit compares every leaf and verifies
hashes, types, keys and lengths. Physical numbers have relative tolerance
2e-12; quadrature ERROR ESTIMATES use1e-3 relative tolerance; the
near-zero refinement diagnostic has1e-12 absolute tolerance. The absolute
floor for the relative comparisons is1e-300. Unit tests reject physical
drift, changed booleans and missing structure. The first audit happened
to match exactly; that does not erase the earlier failed runs.

The high-precision audit separately replays exactly. Earlier entropy-bound
report replay remains exact. Scientific reproducibility and bitwise
reproducibility are distinguished rather than silently interchanged.

## Provenance and commands

Parent report: data/derived/quantum-cubic-remainder-v1/report.json
SHA256:fe5c88df57a3facf1fdc37d47b0495ee469f012126a57998f914c7be6cab621c

Parent script SHA256:
65765a1ab9ec137e125e08c2a70ee1cba5c7017c4371fbc65e725a8538c249f2

Protocol SHA256:
1ad3012d7deba627648322036dd9426d121de519b17cfecb868e195b56dc82e8

Precision report: data/derived/quantum-cubic-remainder-v1/precision-audit.json
SHA256:abb51803681622b6d735a755755d84455870e36be11128562f52ec895afa740e

Precision script SHA256:
65fe82680e3b92505d382db319c1c509b10300974dd3a3b57542b66543ef2e25

Numerical replay policy and receipt:
data/derived/quantum-cubic-remainder-v1/numerical-replay-audit.json.
It pins the parent and replay-audit script; its difference list is a
historical receipt, not an assertion that every future run is bitwise equal.

Replay receipt SHA256:
72b35e7bb2f9799bf94b586fef37dcede51fc59f6b267802570c17d06a37b869
The follow-up numerical replay passed with5changed leaves, all within its
predeclared tolerances. All batch processes are terminal.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_cubic_remainder_replay.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_cubic_remainder_precision.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy*.py'
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic*.py'
```

## Physical application gate

Next work must concern the SAME Delta3/2 local-quench scalar wedge, not
another easier toy. The required statement is a regulator-uniform
M3_sigma(delta)<=C(t,c)R^9, or evidence that this particular bound cannot
supply that scaling. A useful failure would identify the offending modes
or nonuniform limit.

1. Specify a physical regulator and state restriction. Arbitrary sampled
   modes with F=.3,.2 are not a frequency quadrature. Finite wave packets
   generally have thermal covariance correlations; they cannot simply be
   treated as independent frequency eigenmodes. Construct the reference
   covariance and excitation consistently before drawing physical conclusions.
2. Preserve full normalization. The earlier exact spectral calculation
   showed high-frequency weight that a fixed small-R cutoff misses. In
   the full state N=1, so the valid general bound is J(1)=1. Do not insert
   the small subsystem N from these two-mode tests into the full-state bound.
3. Seek analytic control of the Schatten-resolvent integral, distinguishing
   occupation, spectral and spatial limits. Low/high s tails for a FINITE
   matrix are not bounds on omitted physical frequencies or on the
   continuum algebra. Establish the relative-entropy limit as well.
4. If the M3 route is too loose or divergent, retain that finding and test
   a better state-dependent signed remainder or a certified enclosure.
   Do not announce a field result merely because every finite cutoff passes.

No community-open problem is yet established, so the original goal remains
active and incomplete. This batch is progress on mathematical feasibility,
not a final theory, empirical confirmation or many-worlds evidence.
