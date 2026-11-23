# Perturbative QNM Method Gate

This batch pins two primary method papers and checks whether they close the
missing dynamical step in the current heavy-field black-hole branch.

## Pinned Methods

Hatsuda--Kimura, arXiv `2307.16626v2`, formulate a perturbed radial master
equation

```text
(d^2/dx^2 + omega^2 - V) Phi = 0
```

and expand the potential, frequency and mode order by order. The first-order
correction is an inhomogeneous equation for `Phi_1` with an unknown eigenvalue
correction. They explicitly treat a deformed metric's tortoise coordinate as
part of the perturbative bookkeeping; this matters for our static corrected
metric rather than being an optional coordinate detail.

Green et al., arXiv `2210.15935v3`, show that the ordinary real-axis QNM
bilinear diverges for decaying modes and construct a finite form by analytic
continuation to a complex radial contour. Their construction is for Kerr's
Teukolsky system and therefore supplies a regularization principle, not an
already-derived Schwarzschild Regge--Wheeler/Zerilli inner product.

## Applicability To This Branch

The local evidence gate confirms that we have a static large-mass source and
background metric controls, but no specified retarded finite-mass stress
kernel. The current scalar-WKB calculation is a massless test-field probe,
not a metric perturbation. We also have not derived the gravitational master
equation for the Matyjasek--Tryniecki corrected metric or implemented a
Schwarzschild-appropriate regulated QNM bilinear/direct boundary solver.

Therefore the method gate is **open in principle but not closed in practice**:

```text
perturbative QNM framework:                 available
tortoise-coordinate requirement:            identified
analytic-contour regularization principle:  available
current gravitational master equation:     missing
current retarded stress response:           missing
current physical gravitational QNM shift:   not computed
new physics claim:                          false
```

This is a concrete narrowing of the search. The next credible calculation
must derive the linearized metric-response/master-equation sector and specify
its causal state-dependent source before a QNM coefficient can be reported.

## Reproducibility

```bash
python3 scripts/audit_qnm_perturbation_methods.py --run
python3 scripts/audit_qnm_perturbation_methods.py --verify
python3 -m unittest discover -s tests -p 'test_qnm_perturbation_methods.py' -v
```
