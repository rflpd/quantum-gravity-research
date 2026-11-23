# Heat-wall and reference results

Previous turn made verified progress. This turn adds source-supported
finite stress, analytically compatible global wall momentum and an important
reference-prescription decision gate. Full reconstruction goal remains ACTIVE;
no entropy, new physics, physical state match or unification is established.

## Main heat-wall experiment

[Protocol](holographic_bulk_heat_wall_protocol_20261012.md),
[derivation](holographic_bulk_heat_wall_argument_20261012.md),
[script](../scripts/holographic_bulk_heat_wall.py),
[tests](../tests/test_holographic_bulk_heat_wall.py),
[review](holographic_bulk_heat_wall_review_20261012.md).

Six gates/full fresh replay pass. Four new focused tests plus four radial
metric dependency tests pass. Full suite not rerun; historical failures
remain. Maximum moment relative error1.78e-15, compatibility2.89e-15,
sampled source refinement5.53e-14. Finite stresses include a point directly
on source support. Actual reflected source mass=.06356570838080014.

The stress moments satisfy tau0=32*pi*G*M, permitting direction-independent
zero-momentum boundary data. An analytic radial construction gives smooth,
integrable global initial tensors at fixed positive wall and heat cutoffs.
The report does not compute an entire global metric or its horizon behavior.

Noncommuting half-density heat variation agrees with metric finite
differences to1.71e-10; source-functional derivative error2.58e-11.
The saved 4.36037% omission concerns the half-density heat term. The later
equivalent scalar split gives4.83038%; neither includes quantum reference
or operator variations. Do not conflate the two splits.

Main [report](../data/derived/holographic-bulk-heat-wall-v1/report.json), SHA256
`cc44cdaba6573d8ea719eefab037e81ce7190a8eae13e8722c2525332c9a340f`.

## Reference diagnostics, including failure

The exact finite Gaussian identity distinguishes canonical covariance/stress
from the complete metric derivative of a reference-subtracted action.
Following the full varied geometry with the vacuum subtraction sets the
first-order source coefficient of log Z to zero; freezing the reference need
not. Neither changes normalized covariance at fixed geometry. Choosing the
correct extension requires the physical state/action dictionary.

The [first diagnostic](holographic_bulk_heat_reference_protocol_20261012.md)
passes its representation/covariance checks but FAILS both discriminating
reference gates: fixed target=-1.96e-17 rather than declared magnitude>1e-6.
Its huge relative errors divide by a degenerate target and are not evidence
against the identity. Report and protocol unchanged; full replay matches
with scientific exit1. An earlier NumPy boolean serialization error was
fixed before that report was written; no scientific threshold changed.

Failed [report](../data/derived/holographic-bulk-heat-reference-v1/report.json), SHA256
`71512477b94346ff864785c7629655e92c85e613ee1fec80d1e041b6ad4f7d40`.

A [separate declared constant-mode control](holographic_bulk_heat_reference_nondegenerate_protocol_20261012.md)
has analytic fixed target=-.432925380478605. Its numerical derivative is
-.432925389759475; moving-reference derivative=-6.48006e-9, consistent
with zero at the declared precision. Both have covariance derivative error
4.28050e-8. All four follow-up gates/full fresh replay pass; this does not
erase the original failure or select a physical reference.

Follow-up [report](../data/derived/holographic-bulk-heat-reference-nondegenerate-v1/report.json), SHA256
`76edd0282ac4fe398e543999b66567352ad63aa3a25bff3222aa53339ce8d42e`.

All18 immediate provenance entries across the three reports verified.
Reviewer complete/closed and all parent batch jobs terminal.

## Next, before more metric production

Follow the [reference and state dictionary gate](holographic_bulk_reference_dictionary_next_20261012.md).
Determine what varies in the physical preparation reference and normalization;
do not assume base-geometry agreement specifies metric derivatives. Then
evaluate combined quantum boundary/reference terms and select global metric
data. Keep physical mixed correlator, modular/QES, matter, state normalization
and all same-order counterterms in the original unfinished objective.
