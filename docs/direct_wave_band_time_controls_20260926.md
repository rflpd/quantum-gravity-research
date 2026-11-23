# Candidate Interval And Band-Edge Controls

## Declared Setup

Used only saved uniform and Gauss-64 physical spectra. Candidate interval
100..200M and negative control 300..400M were fixed before this batch, following
their exploratory selection in the previous batch. This is not independent
confirmation of an interval selected before looking at the data.

Compared hard band [0.1,0.9] with degree-seven band-edge tapers of width 0.05
and 0.1; retained all three source startup windows. Time step 0.25 versus 0.5
checks interval norms. Norms now use Simpson integration over time rather than
unweighted sample sums; slight differences from earlier ratios are expected.
Uniform coarse/fine, uniform trapezoid/Simpson and Gauss comparisons retained.

## Results

For the 100..200M baseline, across the three edge choices:

- Frequency refinement relative error: 1.91e-4 to 2.16e-4.
- Gauss versus fine uniform: 2.01e-6 to 2.13e-6.
- Trapezoid versus Simpson: at most 1.23e-5.
- Time-norm refinement: at most 6.01e-10.
- Band-edge taper change from hard band: at most 5.83e-4.
- Source-ramp difference/baseline: 4.39e-4..5.11e-4 for 30M, and
  0.002281..0.002330 for 90M, relative to the 60M source ramp.

These tested comparisons are below the diagnostic 1% threshold. They do not
bound missing frequencies, physical prehistory, angular conversion or strain.

The negative control fails: uniform refinement differences are ~8.1 relative
and Gauss differences ~6.6. Band tapers change that late interval by up to
2.21%, but do not cure its disagreement. Smooth-looking or locally tiny startup
ratios in that interval must not be interpreted while the response is unresolved.

## Physical Timing Caution

Source trajectory markers show that the horizon gap falls to 90% of its initial
value at source time 116.78M, and to 75% at 203.54M (radius 3.0877M).
These are source-coordinate markers, not observer arrival times. They warn
against simply calling the numerically favorable 100..200M response interval
the late plunge or ringdown. A physical timing comparison remains necessary.

## Reproduction And Provenance

```sh
env OPENBLAS_NUM_THREADS=1 .venv/bin/python scripts/direct_wave_band_time_controls.py
```

Immutable output: `data/derived/direct-wave-band-time-controls-v1`. Three
response-control arrays and recorded dependency hashes independently verified.
No new source evaluations, downloads or running jobs. Command exited zero.

## Next Decision

Preserve the candidate interval as a limited numerical control, not the research
target. Improve the late-time transform using higher-order off-grid frequencies
and compare complex responses on the full fixed interval, with the negative
control retained. Then map source evolution and response timing before making
any ringdown-fit claim. No validated full waveform, discovery or quantum-gravity
constraint has been established.
