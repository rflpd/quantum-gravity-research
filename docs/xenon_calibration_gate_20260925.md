# XENON calibration specification gate

Previous turn: progress (background normalization checked). This turn:
progress (published calibration acquired, rendered, and numerical convention
ambiguity quantified). No discovery or independent experimental validation.
Overall goal active. Heavy-field work remains closed, not restarted.

## Source

PRD111,062006(2025), DOI10.1103/PhysRevD.111.062006,
https://publikationen.bibliothek.kit.edu/1000180409/158166183 .
Acquired by `scripts/xenon_calibration_source.py`;9,056,695bytes,
SHA256 `383c2bea69bfe528f6d29775335340f1322d537482c4efcc8b8070dc8d7a2fe7`.
PDF, text, receipt: `data/raw/xenon-calibration-v1/`.
Pages23-24 rendered and visually inspected, especially Eqs13-15 and Fig23.

Figure23 contains fitted coefficients for width, shape, and energy bias.
It therefore advances beyond the earlier paper's qualitative description.
However, its omega/E and alpha/E axis labels differ from the displayed
formula labels omega and alpha. Eq15 has a squared denominator absent in
the Fig23 variance expression. Neither issue proves a problem in the
collaboration's actual analysis software.

## Numerical diagnostic

Eq13 defines a skew-normal density. Its variance follows directly as

  Var = omega^2 * (1 - 2*alpha^2 / (pi*(1+alpha^2))).

`scripts/xenon_skew_convention_control.py` compares four readings of the
Fig23 labels. SciPy skewnorm moments agree with direct PDF quadrature and
the expression above. `-W error` run completed exit0; artifact:
`data/derived/xenon-skew-convention-v1/report.json`.

At2.82keV the four readings give sigma/E approximately7.72%,6.25%,21.76%,
and17.63%. Treating both plots as normalized by energy gives the last value,
qualitatively consistent with the plotted resolution near17%. This is an
inference from visual consistency, not calibration-point fitting or proof
of the implemented convention. The squared-denominator Eq15 would give
21.67% under that interpretation. No plot coordinates were digitized into
measurements. No response PDF was fitted to the433 science events.

## Decision

There is enough information for a nominal response hypothesis, but not a
qualified uncertainty model for a new empirical collapse constraint.
Missing: covariance of fitted response coefficients, numerical efficiency
uncertainties, a confirmed convention/implementation and matching analysis
version. These are in addition to unavailable component-background inputs.
A pointwise central-value response is not a guaranteed minimum acceptance.
Do not advertise a conservative physical bound by silently ignoring that.

Close new empirical fitting on this release for now; preserve all acquired
events, sources and scripts. Do not spend another batch refining moments,
scanning arbitrary kernel parameters, hunting the same inaccessible links,
or presenting a paper-label inconsistency as new physics. Reopening needs
a concrete calibrated public response or independent confirmation of the
missing analysis specification. No claim that the experiment itself failed.

Next route selection should prioritize public full likelihood/response
releases and a derived observable with attainable sensitivity, before
acquiring more event data. Recent radiation sources remain useful prior art,
not justification for endless repetition of already-published tests.
No messages sent or files deleted; all processes terminal.
