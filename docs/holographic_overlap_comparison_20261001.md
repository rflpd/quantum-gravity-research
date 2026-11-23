# Three targeted overlap checks

Date: 2026-10-01. This is selected-section review, not exhaustive full-text
validation of each theorem. It follows the
[abstract-screening priorities](holographic_screening_results_20261001.md).
All three sources are archived by `scripts/holographic_overlap_sources.py`.
No source inspected below directly supplies the exact continuum theorem
we are using. That conclusion is limited to the identified results and
does not establish novelty or resolve every remaining escalation.

## 2503.08698v2

[Gauvin, revised September 12, 2026](https://arxiv.org/abs/2503.08698v2):
sections 2.1, 3.1-3.2 and 4.1. Theorem 3.1 assumes a positive scalar
response with Lipschitz logarithm and supplied range/slope budgets. Its
output bounds directed Bregman asymmetry, not an absolute cubic error in
our reference-relative L4 norm. The finite-state discussion explicitly
separates fixed-space copy limits from continuum regulator limits.
The thermal CFT example uses known modular data and a different state
family. To apply this method to our tangent, we would first need the
continuum response and its budgets, which the theorem does not supply.
Disposition: useful conditional comparison machinery; not a replacement
for our cutoff transfer. This does not independently validate the source's
sharpness proof.

Local [text](../data/derived/holographic-overlap-audit-v1/2503.08698v2.txt),
lines 140-310 and 321-440. PDF extraction emitted a font-type warning,
preserved in the receipt. Relevant hypotheses and equations were also
checked against the [HTML version](https://arxiv.org/html/2503.08698v2).

## 2509.18464v2

[Jiang et al., revised February 22, 2026](https://arxiv.org/abs/2509.18464v2):
sections 6.3, 7 and 8. The calculation concerns the first-order modular
Hamiltonian of a weak future-wedge perturbation. Contact contributions
matter for the modular automorphism condition. The conclusion explicitly
labels its proposed all-order exponentiation as conjectural; its worked
correlators use integer conformal dimensions. It therefore does not prove
our finite-epsilon entropy remainder or cover our Delta=3/2 state by an
automatic substitution. The operational lesson is to retain contour and
contact prescriptions in any response calculation, not to infer an entropy
bound from formal modular expansions. Disposition: relevant warning and
method, not a solved overlap.

Local [text](../data/derived/holographic-overlap-audit-v1/2509.18464v2.txt),
section 6.3 and conclusions at lines 2581-2700. Empty extraction stderr.

## INSPIRE 2143045

[Wang, Erdogan and Bloch, author manuscript v2, February 6, 2022](https://bloch.ece.gatech.edu/ISIT2022-covert-bosonic.pdf):
section 3, Lemma 5.2 and Appendix C. A fixed thermal single-mode channel
and QPSK ensemble yield a fidelity expansion. Appendix C bounds a
Hilbert-Schmidt perturbation and invokes Grace-Guha Theorem 5, writing a
big-O remainder with channel parameters held fixed. It does not construct
a growing family of wedge algebras or provide our relative-L4 entropy
constant. Even a correct fixed-oscillator estimate does not imply a
regulator-independent field-theory estimate. Disposition: no direct
replacement found; we have not proved the author's special-case expansion
invalid. Separable Hilbert space alone is insufficient to infer the
uniformity we need.

Local [text](../data/derived/holographic-overlap-audit-v1/Wang2022-author-v2.txt),
lines 505-520 and 1181-1295. This is the longer author manuscript, not
a claim to have reviewed the IEEE proceedings version. The DOI is
10.1109/ISIT50566.2022.9834394. Empty extraction stderr.

## Consequence

These three selected results do not close our original novelty audit.
Keep the other escalations open and compare them at their actual order
and state assumptions. The next-order target also requires the
[metric, shape, state and renormalization ledger](holographic_next_order_ledger_20261001.md).
The associated static benchmark is a controlled implementation step,
not a substitute for completing that audit.
