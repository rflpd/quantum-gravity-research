# High-Spin Prediction Gate

Previous goal turn: progress (released posterior contract and spectral summary).
Decision: **HOLD_GW190521_EDGB_PRODUCTION**. This is a local model/data readiness
decision, not a claim that high-spin gravity is unknowable or that no suitable
calculation exists anywhere. No new physics, posterior bound, or likelihood fit.

## Current Primary-Source Check

[Chung and Yunes v2, July 2026](https://arxiv.org/html/2506.14695v2) presents
ringdown searches for curvature-coupled fields and reports no evidence for
them. Its calibrated range is moderate spin. Appendix C6 tests mock high-spin
extrapolations for a dynamical Chern-Simons/GW150914 analysis with predominantly
in-range support. That check does not validate the EdGB 220/330 spectrum for
our high-spin GW190521 release. Prior work is not our discovery.

Archived this version, 335,601 bytes; source hashes and table-inventory replay
pass. No analysis code or posterior collection was acquired from that paper.

[Quadratic gravity scalar QNMs](https://arxiv.org/abs/2604.02214) extends scalar
mode calculations to spin 0.99. It is not the coupled gravitational spectrum
required here. [High-spin background metrics](https://arxiv.org/abs/2510.05208)
likewise do not by themselves supply gravitational-mode corrections. These
abstract records were browser-reviewed, not locally archived. This bounded
search did not verify a replacement covering the required two-mode sector
and high-spin range with adequate errors.

## Physical-To-Reference Map

The following is our analytic contract, not a performed inversion. Let
Omega_220(chi,q) be the physical dimensionless complex frequency, with
negative imaginary part, and Mdet=(1+z)*Msource. In geometric time units:

    f220 = Re(Omega_220)/(2*pi*Mdet)
    tau220 = -Mdet/Im(Omega_220)
    Q220 = pi*f220*tau220 = -Re(Omega_220)/(2*Im(Omega_220)).

The released reference Kerr parameters solve

    Q_Kerr(chi_ref) = Q_physical(chi,q)
    Mdet_ref = Re(Omega_Kerr(chi_ref))/(2*pi*f220).

This requires an invertible local quality-factor branch and a specified
physical mode. Predict the second physical mode using the SAME physical
mass/spin/coupling, then express it relative to the Kerr 330 spectrum at
(Mdet_ref,chi_ref). Its frequency and time ratios define the released delta
coordinates. The likelihood must retain the extraction prior transformation
and nuisance integration; this coordinate relation alone supplies neither.
The coupling q=(alpha_GB/Msource^2)^2 uses source mass, not detector mass.

At q=0 the physical and reference Kerr parameters coincide on the same branch.
Therefore the observed reference-spin coverage warning is relevant to the
GR-limit calibration. Away from zero, the 59.39% fraction above 0.849 is NOT
a measured physical-EdGB out-of-domain fraction. We have not computed that
fraction. This distinction forbids both a naive extrapolation and a naive
physical-spin cutoff on the released reference samples.

## What Changes

Do not spend compute on a production fit, polynomial extrapolation to spin
0.97, or a prior-truncated version of this event/model pairing. Retain the
two HDFs, all sources and the failed qualification trail; they remain useful
for future model validation. Heavy-field closures remain unchanged.

Reopen only with a qualified physical spectrum and error model spanning the
mapped event support, or independently justified information that resolves
the coverage issue. More posterior rows or threads do not supply this input.

Next bounded direction: inspect the newly archived moderate-spin study's
actual mode/parity content and nuisance assumptions. Determine whether its
coupling information survives free mass/spin and excitation parameters, rather
than reproducing a published upper limit with unexamined priors. This is a
specific literature/likelihood qualification question, not approval to switch
silently to another action or call known constraints a unification result.

## Source Replay

Acquisition reused `scripts/edgb_independent_sources.py` with these explicit
module settings, invoked with --acquire; replay omits that flag:

    .venv/bin/python -c "import sys; sys.path.insert(0,'scripts'); import edgb_independent_sources as s; s.RAW=s.ROOT/'data/raw/edgb-high-spin-review-v1'; s.IDS=('2506.14695v2',); sys.argv=['review']; s.main()"

Receipts/inventory: `data/raw/edgb-high-spin-review-v1/`.
All jobs terminal. The broad research goal stays active and incomplete.
