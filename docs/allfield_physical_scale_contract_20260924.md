# Fixed benchmark physical-scale gate

Before calculation: use the existing mode-inventory fixture (e=.3, eta=.5,
mu=1000, chi_h=1) and decimal SI constants from the frozen research-direction
configuration. No species change, mass sweep, new raw acquisition or numerical
Hessian grid. One serial process, under one minute, under 1 MiB output.

Conventions: unreduced M_Pl=sqrt(hbar*c/G), l_Pl=sqrt(hbar*G/c^3).
Canonical magnetic charge q=chi_h*mu^2/e; eta=4*pi*q^2*l_Pl^2/r_plus^2.
The classical RN lapse is 1-(1+eta)/x+eta/x^2, x=r/r_plus.
Thus 2*G*M_ADM/c^2=(1+eta)*r_plus. Source normalization agrees with
[Nomura/Yoshida/Soda v2](https://arxiv.org/html/2004.07560v2), whose RN
asymptotic lapse is 1-2*G*M/r+4*pi*G*q^2/r^2 (HTML Eq159).
These are classical reference scales, not corrected horizon parameters.

Compute r_plus in meters, ADM mass in kg, hypothetical particle mass in kg
and GeV/c^2, and source-frame Hz for the already selected angular frequencies
omega*r_plus/c=.2,.5. These are prescribed reference frequencies, NOT computed
quasinormal modes. No evaporation, abundance or detection-rate extrapolation.

Checks: 60-digit mpmath evaluation, radius from particle Compton wavelength
and from charge/eta agree to 1e-50 relative; reconstruct eta, chi_h, mu;
ADM mass from the sum of RN horizon roots agrees. Independent float arithmetic
must agree to 1e-12. Negative controls reject missing 2*pi and missing eta
in the mass conversion. At fixed particle mass/coupling/eta, increasing radius
by s requires q->s*q, mu->s*mu, chi_h->chi_h/s, not fixed chi_h.
High arithmetic precision does not reduce input G uncertainty.

Persist source/input/code hashes and replay tests without changing old
receipts. Decide whether the fixed benchmark has an established measurement
path. Distinguish numerical quadrature checks, formal loop coefficients,
physical truncation bounds and empirical source evidence. No-go here is not
a universal no-go for quantum-gravity experiments or magnetic black holes.
