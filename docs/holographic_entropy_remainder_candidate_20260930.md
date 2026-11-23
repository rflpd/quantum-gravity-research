# Finite radius entropy remainder candidate

September30,2026. Focused candidate arising from the
[requirement audit](holographic_quantum_requirements_audit_20260930.md).
Status: mathematically precise and relevant; novelty and feasibility NOT
yet qualified. Do not label it a newly discovered open problem.

## Question

For the SAME Delta3/2 scalar one-particle state and vacuum restriction to
a single AdS3 wedge, let D be the full leading-in-G relative entropy and
D2 its quadratic reduced-state term. Can we derive an explicit,
regulator-independent bound on

```text
|D - D2| <= C(t/alpha,center/alpha) (R/alpha)^9
```

on a nonzero stated radius interval, with computable finite C? Begin with
the already tested times/centers and0<R/alpha<=.08; do not assume this
chosen endpoint is achievable. A proof on a smaller explicitly justified
domain would be informative but must not be mislabeled the .08 result.
Alternatively derive a certified enclosure for D that makes the entropy
and matched geometric prediction quantitatively useful at finite R.

The desired output is controlled omitted-entropy error, not another fitted
coefficient, a better D2 quadrature, or merely a finite-dimensional example.
If no such bound follows from the proposed assumptions, identify the failed
assumption or a counterexample instead of pretending that sampled agreement
proves uniform control.

## Why it is a candidate worth qualifying

- Locally archived1705.01486v3 section3.3 explicitly discusses convergence
  obstructions of modular perturbation theory; sections3.4 and3.5 use
  carefully ordered expansions, not a general total-remainder certificate.
- Locally archived1805.08782v3 section6.2 identifies finite intervals and
  analytic continuation beyond the small-interval calculation as further
  work. This establishes a historical limitation, not its continued global
  open status in2026.
- Our exact transformed coefficients and positive D2 spectral integrals
  give concrete state-dependent inputs. They do not by themselves bound
  higher powers of the reduced-state perturbation.

Recent checks on September30,2026:
[2411.19312v1](https://arxiv.org/html/2411.19312v1), abstract and introduction,
assumes Gaussian states and uses a covariance-based entropy calculation.
Our one-particle state is non-Gaussian, so that method does not directly
settle this question. Its versioned HTML was read; PDF not locally archived.
An attempted v3 URL returned404; the landing page confirms v1, which was
then read. No result from the nonexistent version is used.

[2412.10735v2](https://arxiv.org/html/2412.10735v2), section5 and conclusions,
studies relative Renyi quantities and wedge reconstruction, and discusses
nonuniform replica/von-Neumann limits. That does not provide our requested
non-Gaussian vacuum-relative D-D2 remainder certificate. This is a scoped
comparison, not an exhaustive theorem about everything in that paper.
Its versioned HTML was read; PDF not locally archived.

The previous vacuum two-copy modular-flow work is likewise not a proof of
an arbitrary excited-state full-entropy remainder. Search results alone
cannot establish the absence of a relevant general operator inequality.

## First actions and rejection criteria

1. Examine known quantum relative-entropy and Bogoliubov-Kubo-Mori metric
   inequalities. Distinguish a bound of orderD2~R^6 from an R^9 remainder
   bound. A generic inequality already giving the requested result closes
   the candidate as an application, not a new theorem.
2. Start with faithful finite-dimensional reference density matrices and
   the exact integral representation of log. Derive any proposed bound
   symbolically before testing noncommuting examples; include a case that
   violates a commuting shortcut. Tests cannot prove the general inequality.
3. Check whether the needed operator-order or norm hypothesis holds for
   X rho0 X^dagger in our non-Gaussian state as thermal occupation/frequency
   cutoffs are removed. A small R does not imply uniformly small relative
   eigenvalues, as the normalization analysis already illustrates.
4. Only if those gates hold, specify the continuum limit and dominate
   spectral tails. Otherwise record the precise obstruction and reconsider
   the mathematical route. Do not announce a regulator-independent bound
   from a finite oscillator truncation.

An unproved working lead, not a result: the Hessian integral of relative
entropy along sigma+u(rho-sigma) and operator monotonicity may provide a
broad upper enclosure in terms of the BKM quadratic form. Whether that
enclosure can control the R^9 remainder is a separate question; no such
bound has yet been derived, sourced, implemented or claimed in this batch.

This stays within the active goal's quantum entropy/control problem. It
does not authorize a new telescope campaign, new physical field sectors,
spending, external submission or changes to existing hash-pinned reports.
