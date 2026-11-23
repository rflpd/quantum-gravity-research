# Entropic Model Composition Gate

## Status

Conditional consistency calculation, not a discovery, experimental bound or
refutation. Previous goal turn made progress by closing the unqualified qBounce
reanalysis. This batch tests a different assumption: how a one-body reservoir
model is extended to a composite object. Existing mediation-transfer results
were reviewed; their known optical entanglement corollary is not this model.

## Published Input

[Schimmoller et al., arXiv:2012.10626v2](https://arxiv.org/html/2012.10626v2),
Eqs. 5-7, specify a free-particle kinetic Hamiltonian and a unitary-jump
dissipator. Appendix E replaces the particle mass; Sec. V discusses heating.
These are known predictions, not new results here. We inspected these sections,
not an exhaustive literature set. The single-body equations do not by themselves
specify independent constituent reservoirs or a microscopic composition rule.
The 2023 Dirac extension HTML request failed; it has not yet been assessed.

Let U=exp(-i*q*x/hbar), with

    x0(m) = [hbar^2/(2*m^2*g)]^(1/3)
    q(m) = hbar/[x0(m)*sigma(m)]
    lambda(m) = m*g*x0(m)*sigma(m)/hbar
    D(rho) = lambda*(U*rho*U^dagger-rho).

## Local Derivation

The adjoint jump maps p to p-q, so mean force is -lambda*q=-mg.
Momentum variance grows at rate lambda*q^2 (subtract the mean drift).
At fixed sigma, lambda scales as m^(1/3), q as m^(2/3), and the
momentum variance growth rate as m^(5/3).

Assume uniform external g, N identical constituents, independent jump channels,
and translationally invariant internal binding with COM/internal kinetic
separation. For each x_i=R+r_i the jump factors into a COM and internal
unitary. Partial trace removes the latter even for correlated initial states.
Thus the reduced COM jump rate is N*lambda(m), with kick q(m).
Its variance rate is N*lambda(m)*q(m)^2.

Applying the one-body prescription directly to M=N*m at the SAME sigma instead
gives N^(5/3)*lambda(m)*q(m)^2. The ratio is N^(2/3), though both give -Mg.
COM heating rates have the same ratio because both divide variance growth by
2M. This is an incompatibility of these simultaneous modelling assumptions,
not a contradiction in a stipulated collective reservoir model.

For partition-independent independent-jump dynamics within this one-kick
family, choose sigma(m)=sigma_ref*(m/m_ref)^(2/3). Then q is mass-independent
and lambda is proportional to mass. Rates add for arbitrary mass partitions;
the entire COM dissipator matches, not just its first two moments. This rule
is a possible model change, not an inferred law or a claim about the authors'
intended sigma. Correlated reservoir channels are another possible extension.
Position-dependent g, source recoil, relativistic binding energy and internal
mass superpositions are outside this calculation.

## Verification And Provenance

`scripts/entropic_composition_gate.py` retains source HTML and SHA256 receipt in
`data/derived/entropic-composition-v1/`, alongside checks.json. Dimensionless
hbar=g=1 checks use reference sigma=500, not a newly inferred constraint.
For N=8: force ratio 1, variance-growth ratio 4. With mass-scaled sigma,
the jump exponent lambda*[exp(-i*q*delta/hbar)-1] agrees to 1.18e-13 across
four separations. An unequal (1,2,5) partition agrees to 1.36e-20.
Three tests pass: force/noise scaling, full-exponent partition equality and
invalid parameter rejection. These are checks of our algebra, not independent
physical validation. No finite Hilbert-space truncation or observational fit.

## Next Gate

A bounded search for this model plus composite/many-body/coupling terms did
not establish an explicit composition prescription. That is not evidence of
novelty. Before expanding this calculation, inspect the Dirac extension and
the source's reservoir-engineering parent paper for a many-body rule, then
compare with established composition/amplification conditions in stochastic
master equations. Only a genuine unresolved physical restriction would justify
further theory work. Do not claim a new constraint on sigma from this audit,
or repeat the already-known heating/decoherence calculation as a discovery.
Overall quantum-gravity goal remains open.
