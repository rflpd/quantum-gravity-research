# Extra-Dimension Evidence Map

2026-09-22. Approved step5 executed as a model/likelihood/data-availability map.
No empirical fit, new exclusion, candidate detection or author contact.

## Physical Map: Scalar Probe Versus Gravitational Sector

The computed coth response is for a free scalar. It cannot be called a gravity
prediction by replacing the scalar charge with mass. For a concrete conditional
gravity comparison, take the weak-field4D spectrum of five-dimensional Einstein
gravity on a circle: a massless graviton, massive Fierz-Pauli spin2 modes with
m_n=n/R, and matter localized at y=0 coupled to the induced metric. Restrict to
conserved nonrelativistic sources, tree-level exchange, r above any UV cutoff
length and negligible backreaction. No massive vectors couple to these sources.

Also explicitly postulate a stabilized radius: the canonically normalized
zero-mode radion has positive kinetic term and potential m_rad^2*chi^2/2 about
its minimum, with m_rad*r_min>>1. Its exchange is neglected. Stabilization is
an EFT assumption, NOT derived here or asserted to leave every UV model intact.
The flat background and suppression of stabilization-sector mixing are further
assumptions. This is a specified linear exchange sector, not a full nonlinear
or UV-complete theory. Without these assumptions one must retain radion effects
and rederive both the normalization and response.

Han/Lykken/Zhang equations7-10,29,33 and appendixA.1-A.2 supply the mode and
stress-tensor coupling conventions. WARNING: their R is a circumference; our R
is the radius, so R_Han=2*pi*R_here. For static conserved sources, the massive
tensor contraction T_mu_nu T'^mu_nu - TT'/3 divided by the massless contraction
T_mu_nu T'^mu_nu - TT'/2 gives (2/3)/(1/2)=4/3. The cosine-mode squared coupling
adds a factor2. Thus the conditional stabilized-circle potential is

    V_grav(r) = -G4*m1*m2/r * [1 + (8/3) sum_(n>=1) exp(-n*r/R)].

Its excess is4/3 times the scalar excess, not identical to it. The massless
graviton fixes the asymptotic G4. The previously computed dimensionless log
discriminator and fractional EXCESS gap are amplitude-independent; the quoted
fraction of TOTAL scalar response must NOT be carried over unchanged. A full
4D tower with these masses/couplings is still equivalent. A simple massive-scalar
mediator sector is another possible model, but was not numerically explored.

This conditional reduction is established KK physics. We did not derive a
stabilization mechanism, quantize nonlinear gravity or choose a viable cosmology.

## Map To Actual Measurements

For a detector/source geometry and source trajectory, define tau_c(lambda) as
its calibrated vector-force or torque template for a unit-strength Yukawa
potential -G4*m1*m2*exp(-r/lambda)/r. The label c includes acquisition segment,
harmonic and measured component. The gravitational KK correction is

    t_c(R) = (8/3) sum_(n>=1) tau_c(R/n).

The scalar case would have its own physical charge/mass normalization. Template
addition is valid for the specified linear exchange and identical geometry,
trajectory, transfer function and channel selection. It is not permission to
add independent published confidence limits. Source separation uncertainty and
force calibration must be propagated; signed harmonics can cancel.

For point pairs at s>=s_min, the scalar force-tail formula in the contract bounds
omitted modes. For an extended body an ABSOLUTE bound follows by integrating
the omitted pair-force magnitudes over positive mass densities, and taking the
appropriate lever arm for torque. This does not bound fractional harmonic error
near a cancellation. No apparatus-tail number was computed without its geometry.

## Original Experimental Sources

1. [Lee et al., 2002.11761v1](https://arxiv.org/pdf/2002.11761v1), published
   Phys.Rev.Lett.124,101101(2020). Pages1,4-5: measured torque harmonics, fitted
   calibration/geometry nuisance parameters, and a95% bound lambda<38.6um for
   gravitational-strength Yukawa interactions. The authors also report a
   model-dependent toroidal-radius limit30um. These are THEIR constraints, not
   our reanalysis or a statement that38.6um is a universal dimensional bound.
   Their group still links this result on its
   [experiment page](https://www.npl.washington.edu/eotwash/inverse-square-law).
   No machine-readable full likelihood/covariance was found in the inspected
   pages. Fig.5 combines some points for display; it is not the original fit
   dataset. The supplemental endpoint returned401 and the publisher labels it
   subscription-required. We did not bypass access controls or buy access.

2. [Venugopalan et al., published2026 paper](https://web.stanford.edu/group/grattalab/Publications/Gautam_2026_ScientificReports.pdf),
   Scientific Reports16,5180, DOI10.1038/s41598-026-35656-6. Pages3-6 specify
   measured force harmonics, trajectory-dependent templates, likelihoodEq2,
   systematic errors and channel selection. No Yukawa-pattern signal was found.
   Its abstract quotes approximate upper limits alpha~1e7 at lambda~5um and
   alpha~1e6 at lambda>=10um. Those are not sensitivities to alpha of order1.
   Consequently this experiment is not an immediate gravitational-strength
   test of our conditional KK example in that range. Page7 says datasets are
   available from the corresponding author on reasonable request.

These selected2020 and2026 papers establish relevant actual measurements and
limitations. We do not claim an exhaustive global search or that the2020 result
is strongest for every length scale. A2026 review and2025 conference proposals
were discovery pointers only, not substituted for original experimental evidence.

## Public Repository Inspection

The author's [publication page](https://clarkehardy.com/) links
[stanfordbeads/OptLevAnalysis](https://github.com/stanfordbeads/OptLevAnalysis).
Inspected snapshot commit `a2a4afa4b3247ddd116206f585f3662891c9ce5b`, dated
2025-05-15T15:39:25Z; commit API reports tree
`4a62e47913b6f8149ac608c9cdb26fe4d40778de`. This is an analysis repository, not
an authenticated release of the paper's full dataset. Read-only inspection;
we did NOT install, clone, import or execute author code.

- [README at the snapshot](https://github.com/stanfordbeads/OptLevAnalysis/blob/a2a4afa4b3247ddd116206f585f3662891c9ce5b/README.md)
  describes the processing package and expects raw `.h5` files plus config.
  Git blob SHA1 `4f97608a05e73d72492e3dc53446a1a93b45d574`,2016bytes.
- [signals.py at the snapshot](https://github.com/stanfordbeads/OptLevAnalysis/blob/a2a4afa4b3247ddd116206f585f3662891c9ce5b/src/optlevanalysis/signals.py)
  loads `Gravdata.npy`, `yukdata.npy`, `lambdas.npy`, `xpos.npy`, `ypos.npy`,
  `zpos.npy`, `rbead_rhobead.npy` from an external theory-data directory.
  Git blob SHA1 `fd69eb63e66ede3937fda309751a04c5e7f6138f`,7159bytes.
- The recursive API listing was not truncated and contained28 files. It included
  `example_files/TF.h5` (325280bytes) and `example_files/shaking_0.h5`
  (12806192bytes), but not the above model arrays or a labeled full2026 science
  release. We did not download these example binary files or pretend that they
  provide publication-ready science data. Absence in this snapshot is not proof
  that no public data exist anywhere else.

Git identifiers are upstream content identifiers, not locally retained SHA256
receipts for these online-only reads. PDFs and local calculations do have local
SHA256 receipts. No publication-wide reproducibility claim is made.

## Exact Missing Information For A Tower Refit

The2026 paper's Eq2 is a Gaussian likelihood for complex measured force F_c
and template alpha*tau_c(lambda), with a variance per real/imaginary component.
For a fixed common mask and noise prescription, define

    b_n = Re sum_c F_c^* tau_c(R/n) / sigma_c^2
    G_nm = Re sum_c tau_c(R/n)^* tau_c(R/m) / sigma_c^2
    -2 log L(A,R) = constant -2*A sum_n b_n + A^2 sum_nm G_nm.

A=8/3 for the conditional gravitational example; an amplitude-profile check
could use A_hat=(sum b)/(sum G), variance1/(sum G), for known templates/noise
without extra nuisance parameters. This is ordinary Gaussian linear algebra,
not a new method or a fit that we ran. A full covariance replaces the simple
weights above when required.

Individual one-Yukawa likelihoods at best constrain b_n and G_nn under their
own masks. They do NOT supply cross-template overlaps G_nm. Upper-limit curves
contain still less information. The paper also chooses six harmonics according
to goodness of fit, separately by polarity; a tower needs a properly specified
selection rule and renewed coverage/background validation, not silent reuse
of whichever channels improve a new fit.

Minimal usable input is either the calibrated complex force data/noise,
trajectory-specific templates, masks and correlated nuisance information, or
their appropriate joint sufficient statistics with a documented common mask
and coverage procedure. A picture of an exclusion curve is not that input.

## Outcome Of Step5

Evidence map COMPLETE; empirical reinterpretation NOT PERFORMED. Two relevant
experiments and a concrete likelihood map are identified. A scientifically
defensible full-tower reanalysis remains limited by absent accessible joint
inputs in the inspected sources, plus calibration/selection requirements.
The2026 platform's cited reach also does not support a gravitational-strength
discovery claim for this model. No new data samples, posterior or fitted radius.
No author contact, spending or automatic extended search was initiated.
