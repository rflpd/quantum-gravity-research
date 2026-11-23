# Spatial Response And Stochastic Gradient Gate

## Source Reconciliation

[Filzinger et al., arXiv:2312.13723v2](https://arxiv.org/html/2312.13723v2)
defines D as linear separation, distinct from the 2220 km fiber length.
Its Eq. 11 retains the spatial response after active cancellation removes the
leading delay term. Eqs. 12 and the following discussion use a velocity-averaged
direction and a time-average projection about 0.41. The inspected text does not
specify a numerical NPL/PTB D. Thus our notebook longitude finding does NOT
establish that the published bound used 702 km or needs a 6.7% correction.
The paper includes a stochastic-amplitude prescription; its precise coverage
under a vector-gradient model has not been reproduced here.

Important prior art: [Lisanti, Moschella and Terrano, 2021](https://arxiv.org/pdf/2107.10260)
models stochastic field gradients, including direction fluctuations, coherent
limits and likelihoods. That work concerns axion gradient interactions, not
the cavity's dilaton coupling. Transfer the random-field mathematics only after
deriving the cavity observable; do not equate coupling normalizations. The
abstract and introduction were inspected; full likelihood reproduction remains
undone. HTML v2 returned404; the actual record lists v1. No novelty claim.

## Independent Conditional Derivation

Let phi be a homogeneous random-phase scalar wave superposition. Define its
equal-point variance C0, angular Compton frequency omega, and a normalized
nonrelativistic velocity distribution f(v). In the small-baseline limit, a
simultaneous cavity difference is proportional to b dot grad(phi), where b is
the actual separation vector. This statement assumes the low-frequency link
cancellation used in the paper, not an independently verified full servo model.

At equal times the random-phase second moment is

    E[grad(phi) grad(phi)^T] = C0 * omega^2/c^4 * E[v v^T].

For an untruncated Gaussian velocity model with component dispersion sigma and
mean u,

    E[v v^T] = sigma^2 I + u u^T,
    Var(b dot grad(phi)) = C0 * omega^2/c^4 *
                          (sigma^2 |b|^2 + (b dot u)^2).

The ensemble signal mean is zero because phases are random. Replacing v by its
mean before constructing the random-field covariance discards the dispersion
term. A random amplitude multiplying one fixed direction cannot restore that
missing transverse covariance. This is an algebraic statement under the stated
ensemble, not a claim about every coherent stream or about the implementation
behind a published limit.

An independent finite-separation check follows from the same Gaussian model:

    Var(phi(x+b)-phi(x))/C0 =
      2[1 - exp(-omega^2 sigma^2 |b|^2/(2c^4))
             cos(omega b dot u/c^2)].

Expanding gives the gradient expression. Our numerical control integrates
4 sin^2(k dot b/2) over velocities using tensor-product Gauss-Hermite quadrature,
checks the exact Gaussian characteristic function, then checks convergence to
the gradient limit. This avoids assuming that first moments predict variance.

## Executed Control

`scripts/cavity_gradient_moment.py`; receipt
`data/derived/cavity-gradient-moment-v1/checks.json`.
Illustrative dimensionless sigma=1 and u=(0,0,sqrt(2)), NOT fitted halo parameters.
12 nodes/axis (1728 points) give covariance eigenvalues (1,1,3) to floating-point
precision, versus (0,0,2) for the mean-only prescription. For all three axes,
reducing separation by10 reduces gradient-approximation error about100-fold.
Checks pass, including analytic finite-separation agreement within5e-10.
No measured frequencies or holdout amplitudes were used. No confidence interval,
discovery probability or improvement in experimental sensitivity follows.

## Consequence For The Next Experiment

In the short-coherence-phase-spread approximation, the rotating-baseline signal
can be represented with three cosine and three sine quadratures:

    y_i = b(t_i) dot [a cos(omega t_i) + d sin(omega t_i)].

The independent Gaussian vector quadratures have covariance proportional to
M=E[v v^T], giving K_ij proportional to
b(t_i)^T M b(t_j) cos(omega(t_i-t_j)). This rank-at-most-six construction is a
coherent approximation, not a substitute for finite-coherence integration.
Earth orbital phase/motion and the kinetic-frequency spread must be checked
before using it across disjoint windows; a long spatial coherence length alone
does not justify temporal coherence over their full span.

Next bounded task: read the prior-art coherent likelihood, derive the correct
normalization and applicable coherence range for these windows, and test the
six-quadrature response against instrumental sinusoidal/solar-day nuisance
spaces using masks only. If the response is not distinguishable at a defensible
noise level, close this discovery route instead of fishing for peaks. Keep the
holdouts unopened. Do not reopen the stopped heavy-field production branches.

Previous geometry turn is classified as progress: independent replay and input
checks changed the next action. This turn changes the candidate signal model,
not the goal. No jobs remain running. No new physics is established.
