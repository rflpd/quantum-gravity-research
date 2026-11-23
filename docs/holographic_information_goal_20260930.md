# Quantum Information and Black Hole Dynamics

Approved research direction, September 30, 2026. The persistent goal was
checked active with this revised objective. This document replaces the old
open-ended objective as the working direction, without deleting its evidence.

> Investigate whether a controlled string/M-theory or holographic model can
> connect quantum information to black-hole gravitational dynamics. Reproduce
> necessary benchmarks, then derive and challenge one distinct prediction or
> consistency constraint. Prioritise entanglement and geometry; treat
> many-worlds as a hypothesis, not an assumption. Work in bounded, evidence-led
> batches, preserve local documentation and reproducibility, and distinguish
> known results from discoveries.

## Starting Evidence

The September 17 AdS5 action-nonuniqueness and entanglement-first-law controls
are already done. Do not reproduce them again as new progress. The September
27 string/M-theory branch has 35 dedicated scripts, including restricted
11D reduction, dynamical internal-size fields, quartic curvature, flux and
omitted-field tests. The earlier conversational description of that branch
as only a plan was incorrect. Its partial-action matching failures are
retained; none rejects M-theory as a whole.

The finite-mass matter response on Schwarzschild is a separate unfinished
semiclassical branch. Do not identify that scalar with a compactification
modulus or transfer its response directly to a holographic model. Its latest
metric-source script completed before an interruption; its numerical report
exists, but its focused tests and written handover still need closure.

## Distinctions and Evidence Standard

Everett branches, extra coordinates, alternative compactification vacua and
multiple asymptotic boundaries are different structures. None is taken as
evidence for another. This programme imports quantum states, the Born rule,
an action and a specified holographic dictionary; it does not derive all of
them from entanglement. A result must state which structures it assumes.

The initial model is the eternal nonrotating BTZ black hole in AdS3, with
two boundary quantum systems in a thermofield-double state. This is an
established holographic example, not our astronomical black-hole sample, a
new string compactification, or a many-worlds experiment. It is chosen for
an explicit time-dependent correlation/geometry comparison.

## Bounded First Batch

1. Archive and hash Maldacena hep-th/0106112v6, reading equations 2.3-2.6
   and their assumptions. Check the future-directed time convention on
   both boundaries. Use total scaling dimension d=2*Delta of that paper.
2. Derive the time-shifted state's unchanged one-sided density matrices and
   entropy. Check this using at most four qubits, including an incoherent
   mixture with the same marginals and a joint-correlation discriminator.
   The finite system is an algebra control, not a simulated CFT.
3. Compute opposite-boundary BTZ geodesics via an AdS embedding, including
   finite radial cutoff and winding sectors. Check a direct path-length
   integral and the induced metric. Compare to the sourced correlator.
4. Challenge two restricted claims: entropy alone fixes an anchored interior
   distance; a full image-summed correlator can always be replaced by one
   operator-independent geodesic. Preserve failures and assumptions.
5. Record what changed the next action. A benchmark or known counterexample
   is not the requested distinct research contribution. Advance only to an
   explicitly stated extension, with a prediction and a falsifier.

Freeze numerical settings before execution: beta in {1,3}, total operator
dimension d in {2,5}, (tL+tR)/beta in {0,.25,1,2}, angular separation in
{0,.7}, radial-cutoff/horizon ratios {32,64,128,256}, image truncations
{8,12}. Use AdS radius one, horizon radius 2*pi/beta, angular period 2*pi.
Both temperatures lie on the high-temperature side of the ordinary BTZ
thermal comparison. Compare finite-cutoff errors to 1e-4 at ratio256;
image truncation to 1e-12 relative; finite-state identities to 1e-12;
direct path-length quadrature to 1e-8. No fitted physics parameters.

Resource limit: existing NumPy/SciPy/SymPy, one small primary PDF, less than
20 MiB additional storage, no paid services or astronomical downloads.
The workspace had about 102 GiB free at scope selection. These small dense
calculations do not benefit from 32 workers. No unrequested package changes.

## Further Milestones

After the benchmark, choose one controlled extension and derive a distinct
observable or necessary constraint. Check its nearest prior art, nuisance
degeneracies, approximation error and alternative explanations. An internally
verified result still needs a separate derivation or implementation before
being called independently checked. External review is deferred until a
meaningful result exists, consistent with the user's instructions.

Continue only if a batch resolves a required uncertainty or tests a specific
claim. Do not indefinitely refine already adequate decimal precision or
replace the research objective with collecting passing tests.
