# Relational Closure Results

2026-09-22. **Steps 1-6 COMPLETE: known obstruction; universal exact pair-only
closure is false. No new physics, gravity derivation or observational result.**
Contract: `relational_closure_contract_20260922.md`. Steps7-8 were not executed.

## What We Actually Calculated

Three quantum subsystems can have identical complete initial pair density
matrices, yet different later pair outcomes under an identical supplied
two-body interaction. This is stronger than merely matching pair entropies.

With the contract's rho_eta, H=hbar*g*X_1 Z_2, tau=g*t and measurement Y_2 X_3:

    <Y_2 X_3>(t) = eta sin(2 tau)
    P(a,b;t) = [1 + ab eta sin(2 tau)] / 4

At tau=pi/4, the outcomes in order (++,+-,-+,--) are:

| Initial state | Exact probabilities | Pair-only max-entropy prediction |
| --- | --- | --- |
| eta=+1 | (0.5, 0, 0, 0.5) | (0.25, 0.25, 0.25, 0.25) |
| eta=-1 | (0, 0.5, 0.5, 0) | (0.25, 0.25, 0.25, 0.25) |
| eta=0 | (0.25, 0.25, 0.25, 0.25) | exact |

The endpoint distributions have total variation distance 1. Any single
pair-input-only predictor must incur TV error at least 1/2 on one of them.
The uniform prediction attains this minimax bound in the specified family.
This is an identifiability limit, not insufficient training or compute.
Maximum entropy remains a legitimate inference choice, not a universally
correct physical closure. The full-support argument for its completion and
the operator derivation are in the frozen contract.

## Useful Mathematical Criterion

There is an exact way to state what extra information is needed. Let V_2 be
the real linear span of identity and Hermitian operators supported on at most
two subsystems, and T map a global state to its pair marginals. For unrestricted
finite-dimensional density matrices, a later observable O is determined by
initial pair data for all states if and only if U^dagger O U belongs to V_2.

Proof: if it belongs to V_2, its expectation is a linear combination of known
pair expectations. Otherwise subtract its orthogonal projection onto V_2 to
obtain a nonzero Hermitian D in ker(T), with Tr D=0. The states I/d +/- epsilon D
are positive for sufficiently small epsilon, have identical pair data and
different expectations of U^dagger O U. This is standard finite-dimensional
linear algebra and tomography, not a claimed novel theorem. Restricting the
allowed states can change the necessity direction; the unrestricted qualifier
matters.

Here U^dagger O U=cos(2 tau) O+sin(2 tau) X_1 X_2 X_3. The triple expectation
is the missing information. It is itself a RELATION, not an extra spatial
coordinate. This calculation identifies what fails, not a unique replacement
theory. It does not establish that all pair data are always insufficient.
The known generic-pure-state uniqueness result in Linden et al. still holds.

## Verification And Reproduction

- 12 frozen cases, three qubits (8 complex state-vector dimensions).
- Independent Pauli-commutator derivation versus SciPy matrix exponential and
  direct Born projectors: maximum probability discrepancy 5.551115123125783e-17.
- Eight unittest methods pass: positivity, marginals, restricted completion,
  all probabilities, endpoint bound, composition, six simultaneous label
  permutations and invalid-input handling. Readout is complete; no postselection.
- Untouched qubit3 remains maximally mixed. No relativistic spacetime is modeled.
- Identical offline replay produced the same result hash; changing a result
  makes the runner refuse overwrite. Source, test, contract and plan hashes,
  Python/NumPy/SciPy versions and thread settings are in `result.json`.
- One worker with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. Each CLI command
  completed in under a second. More workers would add overhead to 8x8 matrices.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python -m unittest discover -s tests -p test_relational_closure.py -v
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 .venv/bin/python scripts/relational_closure.py
```

Result: `data/derived/relational-closure-v1/result.json`
SHA256: `73d617d060e34c4cd45b42f297d753be3898e937686e81770d5fbe20cfe528c5`.
No archived science suites were rerun. No installs or observational downloads.
Acquisition accounting remains 2,213,979,527 bytes: web reading is not counted
as retained local source acquisition. Two additional primary texts were read
online, one cached holographic text revisited; the contract records versions,
locations and failed exploratory version requests. No remote PDF hashes claimed.
Cached Faulkner PDF hash rechecked successfully. All new batch files are tiny
relative to the 50MiB cap; disk remains above the 100GiB floor. No background jobs.

## User Question: Could Extra Dimensions Be Missing?

Yes, additional spatial dimensions are a legitimate hypothesis, already studied
in string theory and extra-dimensional gravity. They are not inferred by this
calculation, and the number of quantum subsystems is not a spatial dimension
assumption. A three-qubit Hilbert space has complex dimension eight; it is not
an eight-dimensional physical space. Our earlier AdS5/CFT4 nonuniqueness test
also already involved a five-dimensional bulk, as a mathematical model.

The research question for an extra-dimensional model would be its specified
geometry, compactification/scale, matter coupling and resulting distinguishable
observables, with the observed low-energy regime recovered. Possible signatures
are model dependent, not consequences of merely increasing dimension. CERN's
[overview](https://home.web.cern.ch/science/physics/extra-dimensions-gravitons-and-tiny-black-holes/)
and [CMS explanation](https://cms.cern/physics/detecting-extra-dimensions) describe
experimental searches. These explanatory pages are not evidence for a detection
and are separate from the primary-text reading budget.

Adding uncorrelated spectator quantum factors leaves this witness intact:
rho_eta tensor sigma, H tensor I and O tensor I reproduce the same outcomes.
This is not a theorem ruling out spatial dimensions. It shows that enlarging
the available state space alone does not repair a predictor's discarded data.
No extra-dimensional simulation or new branch was automatically started.

## Decision

Keep higher-order and intervention-dependent relations in view. Do not pursue
universal exact pair-only closure or advertise this GHZ control as a discovery.
The known gravity dictionary and action-identification problems remain distinct
and unresolved. Broad unification goal unfinished. No automatic second batch,
literature loop, expert outreach or new downloads.
