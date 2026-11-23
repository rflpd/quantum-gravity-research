# nuSQuIDS Decoherence Contract Audit

## Outcome

Public propagation code exists, but a runnable IceCube empirical replay is
still unqualified. A static phase-preset basis mismatch was found in the
selected nuSQuIDS example. This is not new physics, an externally confirmed
bug or evidence that the IceCube paper's likelihood is wrong.

The previous batch was progress (primary sources and data-access result).
This batch pins upstream code and narrows one concrete model-contract issue.

## Data Access Check

Searches for `"9WGYQN" IceCube download` and `nuSQuIDS decoherence github
IceCube public data 2024` located the official release, software, and papers,
but no official alternate host for the matching event/MC/systematic package.
The public release index points back to the same release page. The separate
IceCube Open Data Project describes calibrated detector hits, not the matching
selected atmospheric-neutrino likelihood input. It was not substituted.
No denied Dataverse endpoint was retried and no access restriction bypassed.

Stop the current empirical replay attempt pending access to the actual release
or a documented equivalent. The archived403 does not prove worldwide
unavailability. No event data, detector simulation, nuisance tables or fitted
likelihood were obtained in this batch.

## Pinned Implementation

Repository: https://github.com/arguelles/nuSQuIDS
Selected released tag v1.13.3 resolved to
`104914da5a25cb0d1548d19dd9f3161c693ce153`.
This is a selected reproducible version, not asserted to be the analysis's
original commit or the most recent development state.

Captured full tree metadata and three example source files,87526bytes total,
in `data/raw/nusquids-contract-v1/`. Source SHA256 and Git blob hashes verified.
No install, build, dependency download or upstream execution occurred.
Acquisition: `scripts/nusquids_contract_sources.py`.

Source-contract observations:

- Three flavors are the stated tested case; default energy reference is1GeV.
- Example main explicitly selects RandomizeState, gamma9.48e-18eV, n2 and1TeV.
- Dynamics subtracts the configured matrix action with(E/E0)^n scaling.
- General setters check shape; they do not certify positivity of arbitrary
  dissipators. Do not equate an accepted matrix with a valid physical channel.
- The default interaction-basis comment flags unresolved basis work; a mass-
  basis interpretation must be independently checked, not inferred from names.

## Static Finding

In `nuSQUIDSDecoh.cpp`, lines80-89 map standard Gell-Mann indices0..8 to
native indices[0,1,3,4,2,6,5,7,8]. A standard phase-perturbation diagonal has
zeros at0,3,8, hence native zeros should be0,4,8 under this function.

But lines151-160 construct zeros at0,3,8 and pass `standard_gell_mann=false`.
The two resulting native diagonals differ at3 and4. The switch fall-through
adds no further phase zeros, so it does not resolve that mismatch. The state
randomization control has only its identity entry zero and is permutation
invariant; that control passes.

The result is reproducible by `scripts/nusquids_basis_contract.py`; output
`data/derived/nusquids-basis-contract-v1/report.json` retains the arrays,
commit and hashes. All pinned source checks passed. The source-dependent
parser is deliberately narrow; it is not a general C++ interpreter.

## Scope And Next Check

This checks consistency with the example's own mapping, not the actual
SQuIDS dependency basis or runtime behavior. No physical-state counterexample
or IceCube result correction is claimed. The example's exercised state model
does not establish that the phase preset was used in the published analysis.

Next inspect a pinned compatible SQuIDS basis implementation and verify one
vacuum, zero-Hamiltonian, pure-dephasing control. Expected mass projectors
stay fixed and off-diagonal terms decay at the requested rate. Compare the
explicit standard diagonal with the preset, including the underlying generator
ordering. If the static concern is confirmed, preserve a minimal unsent
software-review note; do not expand this into a new-physics claim or indefinitely
substitute software audits for the empirical research objective.

All processes terminal. No external communication, fit or discovery.
