# Next Ten Steps: A Mercury-Style Discovery

Updated: 2026-09-14. Status: approved and in progress; step 3 not complete.

Cross-project revision now [proposed for approval](physics_bridge_next_10_steps.md).
This Mercury plan retains its original progress accounting; the proposed
revision does not complete or erase any unfinished gate here.

## Execution Checkpoint

Steps 1-2 have a verified core Mercury pilot: two ODF arcs, calibrations,
trajectory coverage, independent decoding and an earlier-stage TNF check.
Step 3 computes reference-trajectory observables but has not fitted an orbit.
The largest February outlier now has strong tracking-discontinuity evidence;
a separate paired spike is reproduced as a time-conversion/calibration-boundary
artifact. See `mercury_tracking_artifact_audit.md` for scripts and checksums.
No raw observations have been repaired, discarded or promoted to a discovery.
Steps 4-10 are still pending their gates. Dilaton algebra alone does not complete
the model-search step. The precise-time pilot now runs with original calibration
coefficients and no coverage warnings; four smaller residual changes still need
auditing. Attitude and MET clocks are verified, but antenna-to-center-of-mass
origin mapping is unresolved. Next: close these gates, apply phase centers,
then a fitted short-arc baseline and uncertainty budget. Parallel black-hole
forecast results do not complete any Mercury-specific gate.

## Objective And Evidence Boundary

Find a reproducible discrepancy between observations and established physics,
then derive a physically consistent explanation that predicts independent data.
Mercury's historical anomalous perihelion advance is already explained by GR.
Here, "Mercury timeline" means orbital position and perihelion evolution over
time, with clock and light-propagation corrections included in measurements.
There is no established unexplained Mercury lag in our local results.
No budget or search algorithm can guarantee a final theory discovery.

Audit on this date: `scripts/mercury_hidden_variable_search.py:target_values`
generates Venus/Earth/Mars targets with the GR formula. Its successful recovery
is a synthetic calibration, not an independent empirical test. The difference
between the rounded historical value 43 and the benchmark prediction is not a
measured post-GR anomaly. Existing ledger scores and astrophysical lane weights
are heuristic rankings, not posterior probabilities of new physics.

## Ordered Work

1. **Audit and freeze the evidence.** Label every existing input as observation,
   published fitted estimate, model output, or simulation. Record units, time
   scale, reference frame, uncertainty, source, checksum, code version and
   processing command. Correct overstated descriptions of synthetic controls.
   Deliverable: evidence audit and reproducible baseline. Gate: no theoretical
   target is counted as an independent measurement.

2. **Obtain a small real Mercury tracking sample.** Inspect the NASA PDS
   MESSENGER radio archive, download documented range/Doppler observations and
   required calibration/support files for selected arcs, and verify decoding.
   Tracking measures Earth-spacecraft signals; it is not a direct Mercury
   perihelion measurement. JPL/INPOP ephemerides supply model context, not fresh
   independent observations. Deliverable: verified pilot manifest and coverage
   report. Gate: observables, timing conventions and needed ancillary products
   are available; otherwise restrict the work to published constraints.

3. **Reproduce an established orbital fit.** Choose maintained orbit-determination
   software after checking support for the actual archive formats. Include
   planetary perturbations, relativistic dynamics/light time, station geometry,
   spacecraft forces/maneuvers, solar oblateness and propagation calibrations.
   Fit initial states and relevant nuisance parameters. Deliverable: residuals
   and uncertainty budget compared with a published analysis. Gate: baseline
   discrepancies understood before any new-force interpretation.

4. **Measure what the experiment can distinguish.** Use parameter sensitivities,
   correlations and injected signals to estimate detectable corrections after
   refitting nuisance parameters. Test confounding with solar J2, ephemeris
   errors, solar plasma and spacecraft dynamics. Deliverable: sensitivity map
   and ranked observations worth obtaining. Gate: identify at least one testable
   parameter combination; otherwise change the dataset before buying compute.

5. **Freeze the discovery protocol.** Reserve chronological arcs and independent
   measurement groups before inspecting candidate results. Define noise models,
   a limited initial hypothesis family, search budget and decision thresholds
   calibrated by null simulations including the full search. Include blind
   injections and a no-anomaly case. Deliverable: locked evaluation protocol.
   Gate: controlled false alarms and demonstrated injection recovery.

6. **Search a constrained equation family.** Begin with standard PPN deviations
   and a small, dimensionally consistent force modification such as a Yukawa
   term. Use symbolic regression only within declared symmetries and parameter
   bounds. Require consistent consequences for dynamics and measured signals;
   record when a phenomenological force has no complete theory behind it.
   Deliverable: candidate equations, fitted uncertainties and complexity costs.
   Gate: improvement survives nuisance refitting and search-wide calibration.

7. **Try to eliminate every survivor.** Test alternate calibration choices,
   station subsets, orbital arcs, noise correlations and integration tolerances.
   Run independent implementations where practical. Compare held-out prediction
   with GR using the frozen protocol. Deliverable: rejection/survival report.
   Gate: stable effect and predictive improvement outside discovery data.

8. **Demand predictions outside Mercury.** Carry the same physical parameters
   into applicable planetary ranging, light-delay, lunar or pulsar tests. Choose
   tests from the proposed theory's predictions and regime of validity; do not
   fit an unrelated coefficient per object. Track shared data and priors across
   published constraints to prevent double counting. Deliverable: joint
   consistency report. Gate: no contradiction with stronger existing bounds.

9. **Test whether a survivor advances fundamental theory.** Derive, or obtain
   expert review of, a consistent action/effective theory, conservation laws,
   stability, GR limit and validity scale. A quantum-gravity interpretation
   additionally needs a defined quantum framework and a distinguishing
   observable; fitting orbital motion alone cannot establish unification.
   Deliverable: derivation, failure modes and a new quantitative prediction.
   Gate: physical consistency and empirical distinguishability.

10. **Replicate and select the next decisive measurement.** Package data
    identifiers, scripts, environment, null results and blinded-test outputs for
    independent reproduction. Rank follow-up observations by expected ability to
    distinguish surviving models after systematic errors. Prepare a concrete
    observing/computing proposal before expenditure. Deliverable: reproducible
    result and next experiment. A robust null result yields limits and a revised
    target; it does not trigger endless fitting of the same noise.

## Resources And Project Focus

Steps 1-3 establish whether this is an executable measurement experiment.
Do not presume a complete raw-tracking reduction is quick or available locally.
Use 32 CPU workers for independent simulations/fits only after benchmarking
memory and throughput; cap internal numerical-library threads to avoid
oversubscription. Spend first on orbit-determination expertise, calibration and
independent replication, then on additional compute supported by step 4.
Retain download identifiers, hashes, recipes and results when evicting raw data.

Keep JWST spectroscopy as a separate astrophysics program. Its candidates can
inform black-hole/galaxy physics, but line-ratio anomalies alone do not identify
a gravity correction. Do not combine its heuristic scores with Mercury residuals
into a purported universal evidence score. This plan prioritizes direct gravity
observables for the user's fundamental-theory objective.

## Sources Verified For Planning

- Historical Mercury correction: https://www.esa.int/esapub/bulletin/bullet103/grard103.pdf
- MESSENGER raw radio archive and calibrations: https://pds.nasa.gov/ds-view/pds/viewBundle.jsp?identifier=urn%3Anasa%3Apds%3Amess-rs-raw&version=1.0
- Existing MESSENGER orbit-fit/GR study: https://arxiv.org/abs/1306.5569
- JPL DE440/441 construction from observations: https://ssd.jpl.nasa.gov/doc/de440_de441.html
- INPOP GR and alternative-gravity constraints: https://arxiv.org/abs/2211.04881
- Joint PPN/solar-parameter estimation: https://arxiv.org/abs/1409.4932

These sources establish methods and archive availability. They do not establish
that a new Mercury anomaly exists, that all required products have been locally
downloaded, or that this bibliography exhausts the latest literature.
