# DDO154 Posterior Pilot

## Execution and provenance

Frozen design: `sparc_ddo154_posterior_protocol_20260925.md`. Six branches,
four chains each,1000warmup and2000retained draws per chain. All24chains completed;
48000retained draws saved. Six processes each used four disjoint CPU slots and
four verified local JAX devices:24CPUslots, not32oversubscribed runtimes.
Branch runtimes ranged7.5-17.8seconds including startup/checks/sampling.

Artifacts: `data/derived/sparc-ddo154-posterior-v1/` holds pre-run starts, seeds,
source hashes, full package inventory, raw samples/extras, individual diagnostics
and summary. Environment `.venv-sparc-posterior` is isolated. Core versions:
JAX/jaxlib0.8.1, NumPyro0.19.0, tinygp0.3.0, ArviZ0.22.0, NumPy2.3.5,
SciPy1.16.3, Astropy7.2.0, Python3.12.3. This is NOT the exact author environment;
the full recorded inventory, rather than the core list, governs reproducibility.

Before each branch, two fixed-point likelihood/prior comparisons passed against
the SciPy implementation (largest absolute difference7.28e-12). GP likelihoods
also matched tinygp (largest difference7.11e-15). The same full12point curve,
priors and fixed geometry were retained. Stellar Gaussian priors are unbounded;
the earlier optimization box was not imposed on posterior sampling.

## Declared diagnostic gates

| Branch | Max rank Rhat | Minimum bulk ESS | Minimum tail ESS | Divergences | Qualified |
|---|---:|---:|---:|---:|---|
| NFW diagonal | 1.00050 | 6058 | 4849 | 0 | Yes |
| Supplied pISO diagonal | 1.00059 | 5172 | 4914 | 0 | Yes |
| Density-consistent pISO diagonal | 1.00126 | 5147 | 3808 | 0 | Yes |
| NFW GP | 1.00275 | 1863 | 1646 | 2 | **No** |
| Supplied pISO GP | 1.00674 | 741 | 381 | 23 | **No** |
| Density-consistent pISO GP | 1.01231 | 488 | 306 | 143 | **No** |

All branches pass BFMI and tree-depth gates. GP length>10^2.9kpc occupancy is
zero in every retained chain, despite a boundary MAP candidate in the supplied
pISO optimization. This does NOT prove the boundary mode has negligible mass
or that all modes were explored. None of the GP chains qualifies; their physical
posterior summaries were deliberately withheld. Raw failed samples stay saved.

## Qualified diagonal-branch results

Posterior medians with16th-84thpercentiles:

| Model | log10(M200/Msun) | log10(c) | Chi-square median |
|---|---|---|---:|
| NFW | 10.8043 [10.7448,10.8691] | .7391 [.7127,.7635] | 91.3015 |
| Supplied pISO | 10.1031 [10.0698,10.1393] | .8654 [.8548,.8757] | 59.9713 |
| Density-consistent pISO | 10.7678 [10.7514,10.7850] | 1.7107 [1.6981,1.7225] | 23.1864 |

The corrected-to-literal median mass ratio is4.6204 for this target and these
independent-error assumptions. Thus the local impact survives marginalization
over the retained parameters; it is not just the earlier MAP shift. It is not
a claim that the physical mass of DDO154 has been determined or that its
published mass must change by that amount. No evidence ratio or significance
has been computed. Changing the mean halo expression changes the model class.

## Verification and next action

The existing environment ran56SPARC tests:55passed, one ArviZ-specific test
skipped because that dependency is isolated. Both new posterior-control tests
pass in the isolated environment, including withholding summaries on a single
divergence and moving initial uniform-boundary values inward.

Next diagnose divergent transitions and the distinct GP modes before rerunning:
inspect their parameter locations, energy and covariance conditioning; compare
autodiff gradients with finite differences at problematic and ordinary points.
This distinguishes numerical implementation problems from difficult posterior
geometry. Only then freeze one justified reparameterization/adaptation change.
Do not discard divergences, relax gates, reinterpret GP MAP results as posterior
results, or run a catalogue scan. Preserve this failed pilot unchanged.

Run: `env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 .venv-sparc-posterior/bin/python -m scripts.sparc_ddo154_posterior`.
Fresh output version needed for a further attempt. No compute sessions remain.
This is a locally checked methodological finding, not externally validated new
physics. The wider quantum-gravity research objective remains open.
