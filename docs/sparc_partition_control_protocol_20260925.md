# Partition And Strict-Budget Control

This is a new synthetic bookkeeping control, not a galaxy fit or proof of
five-dimensional exploration. Prior uniform on [0,1]^2. Likelihood is a mixture
of two normalized product Gaussians, weights .35/.65, means (.2,.25)/(.78,.82),
standard deviations (.055,.09)/(.07,.04). Exact rectangle integrals use normal
CDF differences. Split x at4/9 and y at.6: four unequal prior masses.

For region R with prior mass p_R and normalized conditional evidence Z_R,
Z=sum(p_R*Z_R); posterior region probability=p_R*Z_R/Z. Never sum conditional
evidences without prior masses. Unit tests must detect that wrong result.

Two repetitions, seeds10301/10302 for full runs and base+10*(region_index+1)
for conditional runs. Ten runs: full plus four rectangles for each repetition.
dynesty200live, multi/rslice5, dlogz .02, strict60000likelihood-evaluation cap
including initialization. Run qualifies only if remaining logZ estimate <.02,
finite final error <.25 and weighted ESS >=500. Known-answer checks: absolute
logZ error <.3 for each completed run and each recombination, full/recombined
logZ difference <.3, all four posterior region probabilities within .06absolute
of exact values, in both full and partitioned estimates. No seed replacement.

Separately deliberately exhaust cap251with64live,dlogz .001,seed10399.
Must stop with exactly251actual likelihood evaluations, explicit failure status,
partial diagnostic state if initialization finished, and NO final evidence or
posterior summary. Catch the budget exception; never substitute -infinity or
return fabricated samples. Pure unit tests cover exhaustion before initialization.

Save protocol/source hashes before running, exact references, all raw weighted
samples for completed runs and partial state for stopped runs, package inventory,
warnings, input checks afterward. No automatic galaxy launch even on success.
