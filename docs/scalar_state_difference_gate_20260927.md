# State-Difference Response Scope

## Result And Decision

Comparing states can cancel shared geometric renormalization terms, but
does not justify keeping only thermally occupied modes in both factors of
the stress correlator. An exact Wick identity and a retained oscillator
counterexample establish the missing partner contribution. The earlier
8.16 percent figure remains valid only for its explicitly filtered field.
It is not a full Unruh-minus-vacuum stress-response difference.

## Source Review

[Arrechea et al., 2307.10307](https://arxiv.org/abs/2307.10307) explicitly
use finite differences between state stress expectations after renormalizing
one reference state. Its abstract was reviewed here, not its full numerical
derivation. The introduction and Hadamard discussion of
[2409.04528](https://arxiv.org/html/2409.04528) likewise describe this
strategy and the universal local singular structure. Neither source passage
supplies the retarded gravitational response we need. These are one-point
stress methods, not an automatic two-point-kernel completion.

The existing local causal-response source, gr-qc/0209075v1, remains the
reference for metric variation/contact terms. No new PDF was downloaded in
this batch; web review depth and URLs are recorded rather than presented
as a pinned reproduction of those papers.

## Conditional Counterterm Cancellation

On the SAME metric, using the SAME renormalization prescription, a shared
state-independent geometric tensor K_ab[g] cancels from
<T_ab>_A-<T_ab>_B. Its functional derivative also cancels if both state
families are transported along the same metric perturbation and use the
same K[g] throughout. This is an algebraic cancellation, not a prescription
for transporting the states. Varying a thermal state with the metric is not
automatically the same experiment as causal evolution from fixed initial
state data. The state-dependent explicit stress variation remains.

## Exact Separated Wick Identity

For two quasifree real-scalar states on the same geometry, write
W=S+i*E/2, where S is real symmetric and [phi(x),phi(y)]=i*E(x,y).
Their difference deltaS is real, and the causal commutator E is unchanged.
For T_tphi the four differentiated two-point entries are ordered as
(tt', phiphi', tphi', phit'). The connected stress commutator difference is

```
deltaC = i*(deltaS_0*E_1 + E_0*deltaS_1
           +deltaS_2*E_3 + E_2*deltaS_3).
```

Expanding both Wick contractions gives exactly this expression; symbolic
residual is zero. All 16 second derivatives with respect to deltaS entries
vanish. No quadratic occupation-difference term survives. Smooth deltaS
multiplies the potentially singular E and its derivatives; the result is
not thereby smooth. The further retarded coincident extension is not proved
by this separated algebra.

Crucially E is the FULL field commutator, not its occupied-band projection.
For a two-oscillator diagnostic with wi=.2, wj=1.2, ni=.1, nj=0, t=.7,
pair vertices one and scattering vertices zero, the state difference is
-0.1660994741i. Deleting the unoccupied high-frequency partner would set it
to zero. This falsifies that truncation rule, not any black-hole theory;
the fixture is not a black-hole amplitude or a detectability prediction.

## Computational Consequence

There is a potentially useful alternative to a double frequency sweep:
calculate the state-dependent deltaS from the occupied modes, and E from
the classical massive Klein-Gordon initial-value problem. This is our
proposed computational organization, not a claim of a novel identity.
It would include unoccupied partner frequencies without assigning them
artificial occupation or making an uncontrolled finite-frequency cutoff.

For a deliberately band-limited occupation change in scalar ell=1,2 and
external axial L=2,M=0, the checked adjacent-ell rule requires partner
ell=1,2,3; ell=0 contributes zero in this projection. This finite angular
reduction applies only to that restricted state change, not full Unruh
occupations. The partner frequencies remain unrestricted.

## Next Bounded Gate

Test a time-domain massive radial causal propagator with fixed M=1,
mass=.4 and ell=1,2,3. Before using it in the state-difference contraction,
verify its canonical initial jump, flat/constant-potential analytic limit,
causal support and spatial/time-grid convergence. A finite computational
domain must put boundaries outside the chosen time interval's domain of
dependence, or supply checked boundary conditions. Keep all normalizations
and the sign of E versus the retarded Green function explicit.

This would enable a compactly supported exterior state-change diagnostic,
not a full Unruh-minus-Boulware kernel or a horizon-regular comparison.
No larger black-hole run until the propagator controls pass. State transport,
coincident response, mean geometry and a gravitational observable remain
unresolved. The discovery objective is still open.

## Reproduction

```
python3 scripts/scalar_state_difference_gate.py
```

Report: `data/derived/scalar-state-difference-v1/report.json`.
It retains the exact polynomial, all second-derivative controls, oscillator
fixture and script/dependency hashes. No full-suite claim, radial solve,
package installation, observational result or new-physics claim.
