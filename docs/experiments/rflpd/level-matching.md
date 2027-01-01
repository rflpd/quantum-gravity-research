# When the same two length lists give different string masses

[Three-page PDF](../../einstein_level_2909_20270101.pdf) · [LaTeX](../../einstein_level_2909_20270101.tex) · [Exact enumeration](../../../scripts/einstein_level_2909.py) · [Lean proof](../../../formal/TorusPair.lean)

## Question and assumptions

Do two spaces that agree on the lengths of all allowed momenta and all
windings separately have the same physical string masses? Consider the
Conway–Sloane four-tori of [Rabadán and Shiu, §8.1](https://arxiv.org/pdf/hep-th/0212144#page=14).
We use free oriented type II strings with periodic spin structures, standard
GSO projection, zero antisymmetric field, four noncompact dimensions and two
extra spectator circles of radius √2. We set α′ = 2 throughout.

## What I tried

We used the published generators as columns, constructed the reciprocal
basis and searched for momentum and winding whose lengths agree across
the two spaces but whose pairing changes. Below M² = 2 no oscillator
can be excited. The two chiral mass conditions then require total
momentum and winding to be perpendicular. We enumerated the integer
labels with and without this extra condition, including spectator charges.

## First verdict and evidence

At period weights (8, 4, 8/3, 4/3) both sides have eight candidate labels
at M² = 79/72. **Zero survive on plus and eight on minus.** This difference
can be checked by hand on page 2. The first difference in multiplicities
already occurs at 304/288, where both sides have states.

The unrestricted energy sum in [the paper](https://doi.org/10.1088/1126-6708/2003/05/045)
agrees. Extending that equality to physical masses fails in this setting.
Page 3 uses a different witness to show different sets of masses for an
open dense set of full measure in the four positive weights. Exceptional
weights remain unclassified. This is a theoretical comparison within
a model. It supplies no experimental evidence for extra dimensions.

## How to reproduce or challenge it

From the repository root at this revision, run the following with
Python 3.14, SymPy 1.14 and Lean 4.37.1 on PATH. The counting uses exact
arithmetic, strict cutoff 288 M² < 576 and takes seconds on a CPU.

```sh
python scripts/einstein_level_2909.py
python -m unittest discover -s tests -p 'test_einstein_level_2909.py'
python docs/skills/lean-proof-review/scripts/replay.py formal/TorusPair.lean Einstein.TorusPair.excluded Einstein.TorusPair.present Einstein.TorusPair.unpaired
```

Look for the two rows with raw, physical and polarization counts
(8, 0, 0) and (8, 8, 2048). Lean verifies the integer exclusion, one
surviving solution and one rejected solution. The chiral equations,
multiplicities and generic proof require separate checks. A physical
plus state at 79/72 would refute the example. A coincidence at a single
parameter point would be consistent with the generic statement.

## Prior exposure, assistance and credit

Project Einstein · @rflpd · 1 January 2027. Codex assisted with the
derivation, search, checks and writing. Internal checks shared definitions
and some reviewers knew the expected result. No external review is implied.

[Cerviño and Hein](https://arxiv.org/pdf/0910.2127#page=6) tabulated the
vectors used on page 3 and distinguished these lattices by a weighted
theta invariant. [Dymarsky and Shapere, §6.8](https://arxiv.org/pdf/2009.01244#page=73)
give other theories whose spin-summed data agree while their fuller
partition functions differ. [Shiu and Wang, §III](https://arxiv.org/pdf/hep-ph/0311228#page=16)
discuss wrapped branes as probes. We found no previous treatment of this
specific projected mass difference in the sources checked. Priority is open.

## What changes next

Independent checks should start from the published columns, test the
level-matching convention and look for equivalent earlier results.
The open question for the authors is whether §8.1 was intended to extend
beyond unrestricted zero-mode energies to the physical spectrum.
