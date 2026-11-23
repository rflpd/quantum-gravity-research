# Theory Discovery Batch 1: Equations And Decision

Date: 2026-09-18. Approved scope: steps 1-4 of the
[ten-step plan](theory_discovery_plan_20260918.md).
[Frozen contract](theory_discovery_batch1_contract_20260918.md).

**Decision: STOP this candidate as a new-discovery claim.** The bounded source
check found direct prior work on causality-constrained black-hole modes. The
worked argument below yields a useful, checkable restriction, but it is an
algebraic consequence of published predictions, not a new theory or bound.
No distinct novel claim passed the gate. A calibrated prediction-error region
and a specific UV matching prescription remain missing. Do not advance to
observational fitting or automatically start another branch.

## Progress Against The Approved Steps

| Step | Work completed | Scientific gate |
| --- | --- | --- |
| 1. Requirements | Requirements and unresolved assumptions below | Specified; not demonstrated by a final theory |
| 2. Precise gap | Six-source targeted audit, including a 2026 follow-up | FAILED novelty gate for the proposed consistency-to-mode restriction |
| 3. Equations | Same EFT with two explicit assumption variants | Known candidate equations; no new fundamental dynamics |
| 4. Derivation | Correlated-mode identity, conditional envelope, and a causality implication check | Worked attempt complete; NOT a novel-result pass |

The bounded batch is complete, not the ten-step programme. Steps 5-10 were
not executed. The checks below are paper-level algebra, not simulations,
independent expert review or experiments. No numerical science run was needed.

## 1. Requirements And Open Assumptions

| Requirement | This candidate's treatment | Still unresolved |
| --- | --- | --- |
| Tested gravity limit | Recover the GR vacuum equations as the correction tends to zero | No new Solar-System or gravitational-wave fit in this batch |
| Quantum probabilities | EFT interpreted perturbatively, with a Hermitian low-energy action | A UV Hilbert space/S-matrix and its full unitarity are not constructed |
| Physical degrees of freedom | Keep the massless graviton branch perturbatively connected to GR | A truncated higher-derivative equation is not an exact high-energy theory |
| Symmetries/conservation | Four-dimensional covariance; chosen parity-even vacuum sector | Matter couplings and non-vacuum effects need separate matching |
| Entanglement | Compatible low-energy quantum description is required | This classical-background mode calculation neither measures nor explains gravitational mediation |
| Causality | Distinguish full response, scattering delay, and lifetime hypotheses | Their equivalence is not assumed |
| Predictive control | Track coupling, derivative, spin and numerical approximations separately | No certified common remainder bound from the local tables |
| Observables | Tensor gravitational modes with specified frame and polarization | Excitation, finite-time waveform, mass/spin and detector nuisance treatment |
| Deeper theory | Must explain the EFT coefficients and physics beyond its cutoff | No unique completion or unification of matter interactions supplied |

Strings, literal entanglement connections, recycled universes and the user's
intuitions are not premises. A theory of everything would require substantially
more than this vacuum-gravity sector.

## 2. Gap Card And Source Audit

**Candidate claim examined:** applicable consistency conditions produce a new,
controlled restriction on correlated tensor-mode shifts for the existing
parity-even cubic-curvature model.

**Nearest prior results:** Melville already relates IR/UV causality and a
separate QNM conjecture to spectra; Cano supplies the linear rotating-mode
map; Kehagias-Riotto already makes the causality-to-ringdown suppression
argument. The proposed correlation is immediate from their shared-coefficient
structure. We have not identified a substantive difference to claim as new.

The following are relevant-section, equation-level checks, not independent
reproductions of every paper's calculation. All dates refer to pinned arXiv
versions; the journal page was used to check the conjecture qualification,
not assumed byte-identical to the cached preprint.

| Primary source | Exact location and conclusion used |
| --- | --- |
| [Camanho et al. 1407.5597v1](https://arxiv.org/abs/1407.5597v1), reused | Secs. 1, 3.2, 3.5 and 4; Eqs. (3.8), (3.20)-(3.22). Weakly coupled high-energy scattering, helicity-dependent phase shifts and additional higher-spin states. This is not a universal argument that a detected correction proves strings. |
| [Melville 2401.05524v1](https://arxiv.org/abs/2401.05524v1) | Eqs. (1.1)-(1.2), (2.3), (3.15)-(3.16), (3.22)-(3.24), (3.42), (C.6)-(C.7). Sec. 3.2 item (iii), printed p. 23, and the discussion on p. 32 explicitly withhold a proof of QNM causality. Eq. (1.16) also relates cubic and quartic coefficients under its UV assumptions. |
| [Cano et al. 2409.04517v2](https://arxiv.org/abs/2409.04517v2) | Eqs. (3), (9), (47)-(51); Sec. IV C, pp. 12-14. Common-coupling mode shifts, polynomial fits, and limitations of nonlinear-frequency estimates computed from only a linear-order potential. |
| [Silva et al. 2404.11110v2](https://arxiv.org/abs/2404.11110v2) | Eqs. (2)-(5), (8), (15), (63)-(64), Sec. V. Coupling conventions, tensor perturbations and frequency-dependent validity. All overtones cannot be used at fixed EFT parameters. No universal cutoff value is adopted from a plot. |
| [Silva et al. 2601.13411v2](https://arxiv.org/abs/2601.13411v2), revised 2026-04-14 | Eqs. (2)-(10), Secs. V A-C and VI. In the authors' specified nonrotating synthetic signals, identifying both parity modes can be difficult. The frequency-to-waveform relation and initial-data assumptions matter; this is not evidence that detection is universally impossible. |
| [Kehagias-Riotto 2411.12428v1](https://arxiv.org/abs/2411.12428v1) | Eqs. (1)-(10), pp. 2-4. Already argues for suppressed ringdown corrections using weak-coupling causality plus assumptions about new states and short-distance experimental constraints. We do not promote its micron-scale premise into a universal empirical bound on our coefficient. |

Metadata searches also located charged-black-hole extensions and other
recent papers; these were not added to the frozen full-text set. The Tokuda
and Zhang-Ren planning leads were not newly full-text audited. This is a
bounded prior-art decision, not a complete survey through September 2026.

`pdftotext` emitted an xref-reconstruction warning for Silva 2404.11110v2.
Its downloaded PDF passed the versioned receipt/hash check and text extraction
completed. This does not prove publisher authenticity or perfect extraction.
The shared action/coupling convention was cross-checked against Cano and Silva
2026. No result here depends on silently repairing an equation from that PDF.

## 3. Explicit Candidate And Assumption Variants

Use c = hbar = 1 for this section, r_g = G M_source, and the source conventions
of Cano Eq. (3). In vacuum, after the stated field redefinitions:

```text
S = (1 / 16 pi G) integral d^4 x sqrt(-g)
    [ R + C3 I3 + D1 I4a + D2 I4b + ... ],

I3  = R_{mu nu}^{rho sigma} R_{rho sigma}^{delta gamma}
      R_{delta gamma}^{mu nu},
I4a = (R_{mu nu rho sigma} R^{mu nu rho sigma})^2,
I4b = (R_{mu nu rho sigma} Rtilde^{mu nu rho sigma})^2.

[C3] = length^4; [D1] = [D2] = length^6.
C3 = C_ev = lambda_ev L^4 = b1 / Lambda^4.
alpha = C3 / r_g^4;  beta_i = D_i / r_g^6.
```

The leading cubic analysis retains C3; omitted operators remain unspecified,
not proven absent. A real local coefficient C3 gives one real alpha. Adding
independent mode shifts would no longer be this model. Matter terms, quantum
loop/nonlocal terms and parity-odd operators are not exhaustively represented
by this classical vacuum truncation.

**Variant A, low-energy truncation only:** use the leading cubic prediction
inside its stated derivative/coupling domain. No numerical cutoff-to-C3 map,
coefficient sign or common error envelope follows just from dimensional
analysis. Lambda is physical only once defined by a matching prescription;
the decomposition into a dimensionless coefficient and a scale is otherwise
not uniquely measurable.

**Variant B, additional UV assumptions:** keep the same leading action but
assume a specified weakly coupled completion with a physical inverse-length
gap m_* and a justified matching inequality of the form
`|C3| <= K / m_*^4`, K > 0. Here K and the inequality are conditional inputs,
not a new bound derived from Camanho with an identified numerical constant.
Require `m_* r_g >> 1` and appropriate derivative control for the modes used.
Extra higher-curvature terms and new degrees of freedom must be accounted for
at their own orders. This variant narrows predictions by an added assumption;
it is not a distinct discovered fundamental theory or a new fitted family.

**Normalization check:** Melville Eq. (2.3) defines
`epsilon_s = 1 / (G M Lambda)`, not `1 / (2 G M Lambda)`.
Consequently `b1 epsilon_s^4 = alpha` in the action dictionary above.
Using r_s = 2 r_g in its place would introduce an erroneous factor of 16.
Melville's footnote 31 explicitly distinguishes an older r_s-based convention.
The scale name alone is not enough to match two papers.

## 4. Worked Discriminating Argument

### 4.1 Correlated Complex Frequencies

Restore units to define the dimensionless observed angular frequency:

```text
M_detector = (1 + z_cosmological) M_source
W_a = (G M_detector / c^3) omega_a,observed
W_a = W_a,Kerr(chi) + alpha d_a(chi) + e_a
Delta_a = W_a - W_a,Kerr(chi).
```

Here a specifies (l,m,n) and the appropriate tensor polarization; time
dependence is exp(-i omega t), so decaying modes have Im omega < 0.
`d_a` is the dimensionless coefficient in Cano Eq. (47), not a measured
frequency or a free complex coupling. `e_a` collects omitted physics and
approximation errors; it is not assumed to vanish in an application.

For any two nonzero coefficients, the strict linear model implies

```text
Delta_a / d_a = Delta_b / d_b = alpha,  alpha real.
N_ab = d_b Delta_a - d_a Delta_b = 0.
Im(conjugate(d_a) Delta_a) = 0.
```

This follows by substitution, with no causality assumption. A ratio of one
mode's real and imaginary shifts must therefore be compatible with the same
real alpha, and different modes cannot choose unrelated coefficients. If a
coefficient vanishes, use the undivided expression and require that mode's
linear shift to vanish; do not divide by zero.

With remainders the exact algebra instead gives

```text
N_ab = d_b e_a - d_a e_b.
If |e_a| <= E_a and |e_b| <= E_b,
then |N_ab| <= |d_b| E_a + |d_a| E_b.
```

For approximate coefficients `dhat_a` with errors `u_a = d_a - dhat_a`,

```text
Nhat_ab = alpha (dhat_b u_a - dhat_a u_b)
          + dhat_b e_a - dhat_a e_b.
```

The triangle inequality provides the corresponding bound only after supplying
actual bounds on alpha, u and e. Our local table audit does not supply those
certified inputs, so no numerical acceptance threshold is claimed.

This is a model falsifier at fixed known mass/spin/frame and within a
validated error treatment, not a ready observational statistic. Refitting
mass/spin produces additional tangent directions in the frequency vector.
Any future test must project/refit those nuisance directions and include
waveform excitation and detector uncertainty. Independently imposing Kerr
relations during extraction cannot then test those same relations.

### 4.2 Known-Answer Limit

For nonrotating holes, fixed overtone n and large j = l(l+1), Melville
Eqs. (3.42), (C.6)-(C.7) give the leading fractional shifts:

```text
x_plus  = Delta Re(omega_plus)  / Re(omega_GR) = -340 alpha / 729
x_minus = Delta Re(omega_minus) / Re(omega_GR) =  380 alpha / 729
y_plus  = Delta Im(omega_plus)  / Im(omega_GR) = -1132 alpha / 729
y_minus = Delta Im(omega_minus) / Im(omega_GR) =  1028 alpha / 729.
```

Each line suppresses finite-j corrections of order alpha/j and higher EFT
terms; these are not exact l=2 or l=3 predictions. At the displayed order,

```text
19 x_plus + 17 x_minus = (-6460 + 6460) alpha / 729 = 0
257 y_plus + 283 y_minus = (-290924 + 290924) alpha / 729 = 0
85 y_plus - 283 x_plus = 0
95 y_minus - 257 x_minus = 0.
```

For positive alpha, the plus mode's damping magnitude decreases and the
minus mode's increases at this order. This does not establish acausality:
the full modes can remain decaying and the additional resolvability/domain
conditions have not disappeared. Large j here means an overlapping asymptotic
domain inside EFT validity, not permission to take j to infinity at fixed
cutoff. Melville Eqs. (3.15)-(3.16), (3.46) make the finite domain explicit.
These cancellations are elementary consequences of published coefficients,
not new spectral identities of unknown fundamental physics.

### 4.3 Conditional UV Envelope

Under Variant B alone, substitution yields

```text
|alpha| <= K / (m_* r_g)^4
|Delta_a| <= K |d_a| / (m_* r_g)^4 + E_a.
```

The admissible leading shifts lie along the same real one-parameter direction
`alpha d`, now bounded in length. An uncertainty envelope broadens that set
only to the extent justified by E_a; freely shifting each mode is not the
same theory. No values for K, m_* or E_a were inferred in this batch.

As a separate conditional algebra check, Melville quotes the UV inequality
`|b1|^2 < (2/9) c1`, Eq. (1.16), under its referenced scattering assumptions.
Write `q = Lambda r_g`, `alpha = b1/q^4`, `beta1 = c1/q^6`. It follows that

```text
beta1 > (9/2) alpha^2 q^2.
```

This is merely that published inequality in black-hole variables. Lambda
must retain the physical normalization required by the UV argument; arbitrary
rescaling of a bookkeeping Lambda does not preserve the bound. We have not
independently proved the quoted UV sum rule or fully audited its cited
derivation. Thus this is conditional algebra, not our established positivity
bound. It warns against calling an exactly pure cubic action UV-complete;
it does not invalidate retaining cubic effects at leading order when a
consistent hierarchy suppresses other terms. Their *observable* importance
also depends on their own mode-response coefficients, not just beta1/alpha.

### 4.4 Why Analyticity Alone Does Not Fix The Shift Sign

An elementary retarded-response control, not a black-hole model, is

```text
g_gamma(t) = theta(t) exp(-gamma t) sin(Omega t) / Omega
G_gamma(omega) = integral_0^infinity dt exp(i omega t) g_gamma(t)
               = 1 / [(gamma - i omega)^2 + Omega^2],
gamma > 0, Omega > 0.
```

Integrating the two exponentials in the sine gives the stated transform.
Its poles are `omega = +/- Omega - i gamma`; it is analytic for Im omega > 0
and has no response at negative time. Taking `gamma = gamma0 (1-eta)` with
`0 < eta < 1` keeps both properties while increasing the decay time:

```text
tau - tau0 = eta / [gamma0 (1-eta)] > 0.
```

Therefore retarded analyticity by itself cannot require every perturbation
to shorten lifetimes relative to a chosen reference. This familiar control
is NOT a counterexample within Melville's full gravitational EFT assumptions,
nor a refutation of the QNM conjecture, nor a new discovery. It isolates the
extra implication that would need proof. No oscillator simulation was run.

## Interpretation And Stop Decision

The useful discriminator is now explicit: a shared real coupling implies
linked changes of oscillation and damping, rather than arbitrary anomalies.
However, the correlation is already present in the source equations. Adding
a conditional causality envelope does not make it novel or determine a unique
microscopic theory.

Published strong/weak derivative-domain choices already lead to materially
different allowed ranges in Melville Fig. 4 and Sec. 3.1. Their approximate
resolvability bounds are not statistical confidence intervals and cannot be
transferred unchanged to an arbitrary rotating mode. Nor does perturbative
smallness alone imply experimental invisibility: that requires an explicit
measurement-noise and theory-error comparison. The 2026 waveform study is a
further reason to distinguish a mode spectrum from recoverable measurements.

**No novel restriction, UV completion, new empirical bound or GR violation
has been established.** Do not spend more compute reproducing the cancellation
or searching higher overtones outside the EFT domain. Step 5 is not authorized
or justified by this failed novelty gate. Any future proposal must identify a
specific new claim and the missing assumption/error calculation it will solve,
rather than rename this published correlation. Broader discovery remains open.

## Reproducibility And Resource Record

Five new pinned PDFs and SHA256 receipts; reused Camanho PDF verified by its
frozen dependency hash. No author code executed and no new observations.
Acquisition: 10,325,798 retained bytes including receipts, 10.197512 seconds,
one HTTP worker. Cumulative counted acquisition: **2,163,250,347 bytes**.
This is not total local disk usage. Sources and acquisition report:

```text
data/raw/physics-bridge-references/theory-discovery-batch1-v1/
data/derived/theory-discovery-batch1-v1/sources_20260918T085638386826Z.json
```

No numerical science runtime/output allowance was used. SymPy availability
was checked and it is absent in the main environment; no dependency was
installed and no CAS result is claimed. Algebra above is explicit and can be
checked directly. The four source-driver guard tests passed before acquisition.
Offline re-verification passed for all five PDFs/receipts and frozen inputs;
report `data/derived/theory-discovery-batch1-v1/sources_20260918T090307822232Z.json`.
All **164 main-environment software tests passed in 0.945 seconds**; these
tests do not certify the physical derivations or novelty. Separate ringdown
and native suites were not rerun. Logs are
`data/verification/discovery_theory_batch1_{acquisition,offline,tests}_20260918.log`.
No paid work, outreach, deletion, holdout access or protocol changes.

Re-download or verify with the bounded driver (the flag is required to fetch):

```bash
.venv/bin/python scripts/audit_theory_discovery_batch1.py --fetch-sources
.venv/bin/python scripts/audit_theory_discovery_batch1.py
.venv/bin/python -m unittest discover -s tests -v
```

Manifest SHA256: `ce5694f90b0ed80b4d811c3a929ffe4816d73107c7e3594b14c905d77f838b16`.
Contract SHA256: `186b81a99305a3e9e1a0607f13be2325eadb1b1a756e96508fc3a8b0309b1b13`.
The approved proposal, frozen parent/register and prior branch inputs remain
unchanged. This result is not approval to modify them or resume old jobs.
