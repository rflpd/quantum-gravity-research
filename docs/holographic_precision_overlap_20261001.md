# Selected precision-test overlap review

Date: 2026-10-01. Selected full-text review of Chowdhury, David, Dutta and
Mukherjee, [Precision tests of bulk entanglement entropy, 2404.03252v2](https://arxiv.org/html/2404.03252v2).
This is a bounded comparison, not an exhaustive literature assessment.
Equation numbers below follow the archived PDF; HTML numbering differs.

## Source observations

Light-sector states are pure single-particle scalar excitations and
superpositions dual to global descendants; coefficients are unrestricted
within normalized states. The scalar action is quadratic, coupled to
Einstein gravity. [Sections 2.4 and 3.1](https://arxiv.org/html/2404.03252v2#S2.SS4).

Their FLM test combines leading metric backreaction with free-field bulk
entropy. Its first/second orders expand the reduced-density perturbation
for small intervals, not G. [Sections 3.2-3.4.2](https://arxiv.org/html/2404.03252v2#S3.SS4.SSS1).

The displayed scalar formulas retain analytic contributions and leading
nonanalytic powers, with omitted terms; they are not exact interval
entropies. No quantitative uniform interval/state-amplitude remainder is
established in these sections. [Sections 1 and 2.4](https://arxiv.org/html/2404.03252v2#S1).

The separate Banados comparison uses heavy coherent descendant states,
h~c, and includes h^2/c stress exchange in an h/c expansion. Thus explicit
inverse-c terms occur, but this is not a light interacting-scalar entropy
calculation. [Sections 2.6 and 3.5](https://arxiv.org/html/2404.03252v2#S3.SS5).

I found no order-G interacting-scalar entropy or anomalous-dimension
theta^6 log(theta) calculation in the selected sections.

### Local evidence locators

All line numbers refer to
[the archived text](/home/rfl/jwst/data/derived/holographic-binding-audit-v1/2404.03252v2.txt).
These locators contain no additional source summary.

| Sections | PDF equations | Text lines |
| --- | --- | --- |
| 1; 2.4 | (1.4); (2.65)-(2.69) | 158-164; 993-1062 |
| 2.1; 3.1 | (2.30)-(2.31); (3.4) | 625-654; 1410-1430 |
| 3.2; 3.3 | (3.23); (3.52) | 1605-1637; 2201-2218; 2270-2278 |
| 3.4.1; 3.4.2 | (3.107)-(3.109); (3.126)-(3.130) | 3020-3054; 3269-3335 |
| 3.4.2 | (3.136)-(3.138) | 3441-3479 |
| 3.5; 4 | (3.150)-(3.152) | 3586-3634; 3637-3665 |

## Original comparison with our protocol

Power counting is decisive. In our convention c=3/(2G), an O(G) metric
change produces delta A/(4G)=O(G^0). Together with O(G^0) bulk entropy,
this tests the quantum FLM correction beyond classical O(G^-1) RT.
Our requested next coefficient is O(G)=O(c^-1) for fixed light h.
An O(h^2/c) expression with h proportional to c instead scales as O(c);
its printed denominator alone cannot establish the requested quantum order.

The [fixed-theory protocol](/home/rfl/jwst/docs/holographic_fixed_theory_entropy_protocol_20261001.md:11)
uses a convex vacuum-primary mixture. Substituting square roots of mixture
weights into a pure-state superposition creates interference terms and
does not implement that density operator. Our small-epsilon remainder
and its possible G derivative therefore require their own control; see
[the protocol's error restriction](/home/rfl/jwst/docs/holographic_fixed_theory_entropy_protocol_20261001.md:45).

As an independent normalization check, set h=3/4, theta=2pi x and retain
only the primary endpoint in the scalar kernel. Elementary gamma-function
algebra gives

```text
-Gamma(3/2) Gamma(4) / Gamma(9/2) * (theta/2)^6 = -theta^6/140.
```

This is the G^0 endpoint benchmark for our
[replica mixture argument](/home/rfl/jwst/docs/holographic_scalar_log_argument_20261001.md:73).
Our epsilon^2 multiplier follows from two distinct replica one-point
functions, each epsilon C. Exactness of this multiplier at the retained
interval order supplies neither an exact entropy at arbitrary theta nor
a uniform bound on higher interval powers or finite-G state remainders.

The [conditional logarithm](/home/rfl/jwst/docs/holographic_scalar_log_argument_20261001.md:103)
requires physical Delta_X=3+q/c+... and gives
-q G epsilon^2 theta^6 log(theta)/105. Its proposed 27/140 coefficient
additionally assumes q=-81/4. The leading kernel check does not determine
q, resolve scalar mixing/contact contributions, or evaluate the combined
order-G bulk ledger. Keeping a trigonometric analytic term unexpanded
does not restore the omitted scalar descendants or determine their errors.

## External review readiness

This comparison can accompany a request for expert review of the
conditional boundary derivation. The package must still label the
physical binding input and independent bulk logarithm as unresolved,
alongside the spectral and remainder assumptions. Readiness to present
a completed order-G bulk/CFT match does not follow from this review;
the [existing gate](/home/rfl/jwst/docs/holographic_scalar_log_argument_20261001.md:159)
remains applicable. No novelty conclusion is drawn.
