# Equation Workbench

This document collects creative but testable equations for the black-hole
light-cycle project. None of these should be treated as truth by construction.
Each equation is a hypothesis generator that must survive controls, null tests,
and external validation.

## Guiding Principle

We do not directly observe gravity, accretion rate, feedback, or gas collapse in
JWST images. We observe light:

```text
images, colors, spectra, line widths, line ratios, morphology, variability,
X-ray photons, radio/sub-mm context, redshift, and environment
```

So the mathematical problem is inverse inference:

```text
observed light state -> hidden physical state -> evolutionary phase
```

The most useful equations are therefore not single-number "black-hole finders".
They are coupled scores and latent-state models that ask whether an object is
too compact, too hot, too X-ray bright, too line-broad, too variable, or too
out-of-family for ordinary stellar emission.

## 1. Multi-Observable Black-Hole Tension

Define a black-hole evidence vector:

```text
x_BH = [
  C_core,
  R_IR,
  S_line,
  W_broad,
  X_excess,
  V_time,
  D_morph,
  L_lens
]
```

Where:

```text
C_core  = compact-core score
R_IR    = red infrared color or hot-dust excess
S_line  = high-ionization or strong-line score
W_broad = permitted-line width score
X_excess = X-ray excess score
V_time  = variability score
D_morph = disturbance / merger / neighbor score
L_lens  = lensing consistency score
```

Then define:

```text
T_BH = w . robust_z(x_BH | normal galaxies at same z)
```

Interpretation:

```text
T_BH measures how many different ways the object refuses to behave like an
ordinary galaxy at similar redshift, brightness, and environment.
```

This is useful because one feature can lie. A compact red object can be dust, a
line can be star formation, an X-ray excess can be background structure. The
lead becomes stronger when independent channels disagree with the null model in
the same physical direction.

Immediate local inputs:

```text
C_core: JWST cutout concentration metrics
R_IR: F444W/F277W, F410M/F356W, catalog colors
S_line: top_candidate_line_scan.csv and fitted line complexes
X_excess: UHZ1 Chandra aperture/offset/control tables
L_lens: Abell 2744 field membership and published lensing context
```

## 2. Accretion-Oscillation Latent State

The user's core intuition is that the interesting thing may be the cycle or
oscillation in the system. A clean periodic clock is unlikely in sparse JWST
data, but a damped, driven cycle is plausible as a model of galaxy growth:

```text
dG/dt = A_cool - A_star - A_bh + A_return
dS/dt = eps_star G - S/t_star
dB/dt = eps_bh G C_core - B/t_bh
dF/dt = eta_bh B + eta_star S - F/t_fb
dD/dt = y_dust S + y_obsc B - D/t_dust
```

Hidden states:

```text
G = cold gas reservoir
S = star-formation activity
B = black-hole accretion activity
F = feedback / heating / outflow state
D = dust / obscuration state
```

Observed proxies:

```text
S -> UV/optical emission lines, continuum, star-formation estimates
B -> broad lines, high-ionization lines, X-rays, compact hot dust
F -> disturbed gas kinematics, line widths, suppressed star formation
D -> red colors, mid-infrared excess, obscured X-ray hardness
G -> ALMA/sub-mm gas and dust when available
```

Creative test:

```text
Does the learned latent state trace loops or curls in (S, B, F, D) space as a
function of redshift, environment, and compactness?
```

Practical version:

```text
Fit a low-dimensional latent embedding z_phase from images, spectra, and
catalog features. Then test whether known AGN/black-hole anchors occupy a
coherent region or trajectory rather than scattering randomly.
```

## 3. Light-Wave Residual Equation

For spectra, first remove ordinary continuum plus expected emission lines:

```text
F_obs(lambda) = F_cont(lambda) + sum_i A_i L_i(lambda, z, sigma_i) + R(lambda)
```

Then study the residual:

```text
R(lambda) = F_obs(lambda) - F_model(lambda)
```

The creative part is not to call every wiggle a cosmic oscillation. Instead,
measure whether residual structure has non-random coherence:

```text
Q_wave = max_P Power[R(lambda)] / median_P Power[R_null(lambda)]
```

Where `R_null` comes from shuffled residuals, matched noise simulations, or
nearby ordinary galaxies.

Possible interpretations if `Q_wave` is high:

```text
instrument/calibration artifact
unmodeled blended lines
dust/absorption structure
outflow or velocity substructure
multiple unresolved components
real variability only if repeated in time
```

Falsification:

```text
If the same residual pattern appears in many unrelated objects or detector
regions, it is probably instrumental. If it disappears under better line-spread
modeling, it was not a new physical oscillation.
```

## 4. X-Ray Excess As A Probability, Not A Claim

For Chandra-style aperture counts:

```text
N_src ~ Poisson(mu_src + alpha N_bkg)
```

A simple detection statistic:

```text
P_X = P[Poisson(alpha N_bkg) >= N_src]
X_excess = -log10(P_X)
```

But the project must correct for search choices:

```text
P_global = 1 - (1 - P_X)^N_trials
```

Where `N_trials` includes tested positions, apertures, energy bands, offsets,
and filtering choices.

For UHZ1 quick-look controls:

```text
full-band exact-coordinate empirical p ~ 0.041
```

Meaning:

```text
interesting enough to reduce properly, not strong enough to claim discovery.
```

## 5. Black-Hole-Galaxy Imbalance

Early black-hole candidates become especially interesting when the inferred
black-hole activity is too large for the host galaxy:

```text
I_mass = log10(M_BH / M_star) - median[log10(M_BH / M_star) | z, M_star]
```

When direct `M_BH` is unavailable, use proxies:

```text
I_proxy = a X_excess + b W_broad + c R_hotdust - d M_star_proxy
```

Scientific read:

```text
large positive imbalance may indicate an overmassive seed, a bursty accretion
phase, lensing/modeling bias, or wrong assumptions about stellar mass.
```

## 6. Coupled Multi-Observatory Score

The most useful near-term score is deliberately conservative:

```text
Score = sigmoid(
  a1 C_core
  + a2 R_IR
  + a3 S_line
  + a4 W_broad
  + a5 X_excess
  + a6 V_time
  + a7 L_lens
  - a8 Confusion
  - a9 Artifact
)
```

Where:

```text
Confusion = nearby-source crowding, blending, lensing ambiguity, bad background
Artifact  = detector edge, calibration residual, cosmic ray, known bad pixels
```

This equation should produce ranked follow-up targets, not final labels.

## 7. Phase-Cycle Curl Test

If the universe has a detectable cycle structure in these observables, it may
appear as circulation in learned phase space. Let:

```text
z_phase = [z1, z2, z3]
```

be a learned embedding. Estimate a local flow vector from ordered redshift bins,
simulation time snapshots, or inferred physical stages:

```text
v(z_phase) = E[z_phase(t + dt) - z_phase(t) | neighborhood]
```

Then test for curl:

```text
Omega = curl(v)
```

Interpretation:

```text
Omega != 0 means the population trajectory is loop-like rather than a straight
aging sequence.
```

This is the closest mathematical version of the oscillation idea:

```text
not necessarily one galaxy visibly pulsing, but a population tracing a cycle
through collapse, star formation, accretion, feedback, obscuration, and return.
```

Falsification:

```text
If anchors and controls do not form repeatable trajectories after matching for
redshift, mass, selection, lensing, and sensitivity, the cycle claim fails.
```

## 8. Discovery Thresholds

A candidate should not be promoted by one equation alone.

Minimum "keep hunting" threshold:

```text
two independent channels mildly unusual
or one channel strongly unusual plus good controls
```

Candidate "serious follow-up" threshold:

```text
external anchor OR
X-ray/line/color/morphology evidence all point in the same direction
```

Discovery-grade threshold:

```text
formal detection statistics
astrometric consistency
artifact rejection
source-confusion control
comparison to known populations
independent data or literature support
```

## 9. String-Theory-Inspired Search Priors

String theory is not directly testable with these JWST/Chandra data at the
energy scale of fundamental strings. We should not claim that galaxy images or
X-ray photons prove string theory. But we can use string-theory-inspired
thinking creatively as a source of pattern-search priors.

### Extra Latent Dimensions

String theory treats observed reality as a lower-dimensional projection of a
higher-dimensional structure. In data terms, this suggests:

```text
observed features x_obs = projection(hidden physical state Z_high)
```

So instead of forcing objects into two-dimensional color plots, learn a latent
manifold:

```text
Z_high = encoder(images, spectra, X-rays, redshift, environment)
x_obs ~= decoder(Z_high)
```

Testable question:

```text
Do black-hole anchors cluster only after adding hidden dimensions from spectra,
X-rays, morphology, and lensing, rather than in ordinary color space?
```

### Resonance And Compactification Analogy

Compact extra dimensions in string theory produce mode spectra. We can borrow
the analogy for light residuals:

```text
R(lambda) ~= sum_n A_n cos(2 pi n phi(lambda) + theta_n)
```

where `R(lambda)` is the continuum/line-subtracted residual and `phi(lambda)`
is a physically chosen coordinate such as log wavelength, velocity, or rest
frame energy.

Testable question:

```text
Do residual modes repeat across related objects after transforming into the
right rest-frame coordinate, or do they vanish under null tests?
```

Allowed interpretations:

```text
unresolved line blends
outflow velocity components
dust/absorption structure
instrumental resonances
population-level physical modes
```

Forbidden interpretation without extraordinary evidence:

```text
direct detection of strings
```

### Holographic / Boundary-Latent Thinking

The holographic principle suggests that bulk physics may be encoded on a
boundary. As a data metaphor:

```text
hidden engine state ~= boundary observables
```

For galaxies:

```text
accretion/feedback state ~= function(surface brightness profile,
                                     spectral boundary lines,
                                     X-ray leakage,
                                     dust color)
```

Practical test:

```text
Can low-dimensional boundary observables predict which objects have external
black-hole evidence?
```

If yes, the model may have found a compressed observable boundary for hidden
accretion physics.

### Topological Defect / Rare-Seed Prior

Some early-universe theories allow rare compact seeds or defects. We can turn
that into an observational prior without endorsing any one theory:

```text
P(seed | x) proportional to P(rare compact object)
                    * P(high-z mass imbalance)
                    * P(accretion evidence)
                    * P(not artifact)
```

This is useful for UHZ1-like systems, where the tension is not simply "there is
a black hole" but "there may be too much black-hole growth too early."

### Dual Descriptions

String theory often reveals that two very different descriptions can be
mathematically equivalent. For this project, always test dual explanations:

```text
red compact source = dusty starburst OR accreting black hole
line width = outflow OR rotation OR blend OR broad-line region
X-ray excess = AGN OR nearby source OR diffuse cluster background
spectral wave = physics OR instrument OR unmodeled line complex
```

The creative equation must win against its duals. Otherwise it is just a good
story.

## Next Equation-Side Implementation

Build `black_hole_tension_score` into the model table:

```text
inputs:
  existing frontier target rows
  image color/compactness rows
  line-complex fits
  Chandra local excess rows where available

outputs:
  C_core, R_IR, S_line, X_excess, Confusion, Artifact
  T_BH preliminary score
  reason-string for why each object was ranked
```

Then plot:

```text
T_BH vs redshift
T_BH vs compactness
X_excess vs infrared redness
known anchors vs local candidates in phase space
```

Current first implementation:

```text
script: scripts/build_black_hole_tension_table.py
table: data/index/black_hole_tension_scores.csv
plot: data/derived/black_hole_tension_scores/tension_vs_redshift.png
```

This first score is intentionally simple and auditable. It ranks objects by
multi-observable tension, not by certainty.

Current phase-cycle implementation:

```text
script: scripts/build_phase_cycle_features.py
table: data/index/phase_cycle_features.csv
loadings: data/derived/phase_cycle_features/phase_pca_loadings.csv
scaling: data/derived/phase_cycle_features/phase_feature_scaling.csv
plot: data/derived/phase_cycle_features/phase_pc1_pc2_tension.png
plot: data/derived/phase_cycle_features/tension_redshift_curl_proxy.png
```

The first phase table uses bounded component scores from
`black_hole_tension_scores.csv`, robust scaling with a minimum 0.25 scale, PCA,
and a crude redshift-ordered curl proxy. This is an exploratory map, not a
physical proof of cyclic dynamics.

Early read:

```text
UHZ1 separates as an anchored high-redshift X-ray/accretion candidate.
MSA 10025 separates as a high-tension JWST-only pressure point.
MSA 110003 remains a strong line-dominated feedback/comparison proxy.
```

This split is scientifically useful because it prevents the model from treating
all high scores as the same kind of phenomenon.

Current competing-explanation implementation:

```text
script: scripts/fit_candidate_physical_states.py
table: data/index/candidate_physical_state_fits.csv
plots: data/derived/candidate_physical_state_fits/
```

The fitter compares each target against transparent templates:

```text
externally_anchored_black_hole
ordinary_star_forming
dusty_compact_growth
accreting_black_hole
feedback_line_dominated
frontier_red_assembly
artifact_or_confusion
```

Early read:

```text
UHZ1: best fit is externally_anchored_black_hole; X-ray excess supports the
      accretion lane.
MSA 10025: best fit is dusty_compact_growth; still the top JWST-only pressure
           point, but not currently accretion-dominated.
MSA 110003: best fit is feedback_line_dominated; useful comparison object.
```

This is the first practical version of the "dual descriptions" rule: every
candidate must beat the ordinary, dusty, feedback, and artifact explanations
before we call it a black-hole lead.
