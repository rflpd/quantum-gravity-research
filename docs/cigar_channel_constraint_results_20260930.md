# Cigar Phase and Entanglement Constraints

September 30, 2026. The quadratic tensor action is now checked directly.
Under a specified independent thermal-port completion, the exact string
phase changes calibrated correlations but not total reflected-mode/reference
entanglement. A fixed receiver can lose access through mode mismatch, while
different noise states at the same reflection amplitude can eliminate
entanglement altogether. These are known channel principles applied and
challenged in this model, not a discovery or a completed interacting string
description. The original research goal remains open.

## Action and Conserved Flux

[Maharana and Schwarz](https://arxiv.org/pdf/hep-th/9207016v1), equations
2.1-2.8, gives the two-derivative metric reduction. Their dilaton phi equals
twice our conventional Phi. We use two flat brane directions with metric
G=diag(exp(q),exp(-q)), related by a constant rotation to the off-diagonal
tensor polarization. Its determinant is one. The dilaton measure and sphere
H flux therefore do not acquire a q-dependent potential.

Our separate Christoffel/Ricci computation, for arbitrary A(r) and q(t,r),
finds exactly

```text
ds^2 = -A(r) dt^2 + dr^2 + exp(q) dy^2 + exp(-q) dz^2,
R = -A''/A + A'^2/(2A^2) + q_t^2/(2A) - q_r^2/2.
```

This agrees with the reduced metric kinetic term
g^(mu nu) Tr[(partial_mu G^-1)(partial_nu G)]/4. The other constant flat
directions and the fixed sphere contribute no q-dependent terms here.
This is a probe expansion, not a consistent claim that all other fields
remain fixed at nonlinear order: its stress sources them at order q^2.

With A=tanh(r)^2, the action per unit spectator volume, up to a positive
normalization C, is

```text
S2 = C/2 integral dt dr w(r) [q_t^2/tanh(r)^2-q_r^2],
w=sinh(r)cosh(r).
```

Using x=log(sinh r), u=cosh(r)q gives

```text
Lraw/C = [u_t^2-(u_x-f*u)^2]/2
       = [u_t^2-u_x^2-V*u^2]/2 + partial_x(f*u^2/2),
f=exp(2x)/(1+exp(2x)), V=f'+f^2=2f-f^2.
```

The canonical Hamiltonian density is positive since 0<=V<=1. For two
equal-frequency solutions, the derivative of their Wronskian vanishes;
the physical current is proportional to Im(u* u_x), with the first u
complex conjugated. Horizon and asymptotic currents reproduce the prior
flux normalization E and p. The positive Killing-frequency free-field
scattering problem is passive. This statement does not prohibit Hawking
creation relative to a different, globally specified vacuum.

## What the Channel Assumes

Write b_i=R_i*a_i+sqrt(1-eta_i)*h_i, eta_i=|R_i|^2. Transmission phases
can be absorbed into independent phase-invariant h_i states. This is a
stationary quadratic scattering channel after an environment has been
specified. Inserting the exact cigar phase into R remains a conditional
completion, not a deduction of a full interacting string S matrix.

[Bradler and Adami](https://arxiv.org/pdf/1405.1097v3), equations 1 and
19-20, is directly relevant prior art for black-hole Gaussian channels.
Its three-mode formation/Hawking Bogoliubov map is not our stationary
two-port map. It reinforces the need to specify the noise and the state,
not just a classical greybody coefficient. We make no novelty claim for
using Gaussian channels or removing phases by local unitaries.

Quadratures have vacuum covariance I/2. Let D rotate each reflected
frequency by theta_i, X_theta=D*X_0 and Y_theta=Y_0. For the independent
thermal environments used here D*Y_0*D^T=Y_0. The Gaussian channel acts on
the characteristic function of ANY input, not only a Gaussian input, as

```text
chi_out(xi) = chi_in(X^T*xi) exp(-xi^T*Y*xi/2).
```

Substitution proves E_theta = U_D composed with E_0. With an untouched
reference A, outputs differ by I_A tensor U_D. Every entanglement monotone
across A versus ALL reflected modes is invariant. The same argument extends
to independent non-Gaussian phase-invariant environment states using their
rotation-invariant characteristic functions instead of the Gaussian factor.
Unknown phase averaging, restricted access, correlated/squeezed noise, and
inelastic scattering are different channels, not counterexamples to this
conditional identity. It implies nothing by itself about interior geometry,
horizon regularity, or entanglement across the black-hole horizon.

## Executed Challenges

E=(1.05,1.2,2,4), k=(2,4,8), squeezing s=(0.4,0.8), and equal incident
amplitudes f_i=1/2 give 18 five-mode covariance cases. They are discrete
orthogonal mode controls, not finite-duration packets with constructed
preparation times or proven background stability. The k cases use fixed
dimensionless energy, not a single fixed proper-frequency experiment.

Maximum covariance-equivalence error is 1.111e-16; maximum logarithmic
negativity difference is 5.857e-15. The most negative uncertainty-matrix
eigenvalue is -3.054e-16, consistent with roundoff at a vacuum boundary.

For k=4 and s=0.8, logarithmic negativity (base 2) is:

| Environment | Geometric phase | Exact string phase |
|---|---:|---:|
| Independent vacuum | 0.1231910557 | 0.1231910557 |
| Conditional n(E)=1/(exp(2*pi*E)-1) | 0.1201066083 | 0.1201066083 |
| Independent entanglement-breaking thermal ports | 0 | 0 |

The last row uses n_i=eta_i/(1-eta_i)+0.1, with precisely the same complex
R as the corresponding vacuum row. Thus R does not determine entanglement
survival. These are mathematically allowed reduced channels, NOT two
established globally regular NS5 states.

At fixed independently squeezed environment axes, with squeeze parameter
0.3, the covariance-equivalence error becomes 0.2986081. This intentionally
violates phase-invariance. The two negativities are 0.1013737542 and
0.1013758137; the difference is not evidence that the NS5 background prepares
this environment. It identifies the exact assumption on which the theorem
depends.

## Noise Threshold and Detector Restriction

[Holevo](https://arxiv.org/pdf/0802.0235v1), section 6 and equation 36,
gives the known single-mode entanglement-breaking threshold. His amplitude
parameter squared maps to eta, not the cigar level k. In our occupation
convention the criterion is

```text
N_add=(1-eta)*n_h >= eta.
```

Consequently a phase-only correction cannot change this threshold. Direct
two-mode partial-transpose eigenvalues agree with a separate closed formula
to 3.331e-16. At E=1.2 and s=0.8, increasing n_h from 0 to half the threshold
changes negativity from 0.06083229 to 0.03007762; at and above the threshold
it is zero. A few covariance fixtures do not prove a universal theorem;
the source theorem and its parameter mapping supply that wider claim.

For vacuum ports, an ideal geometric matched receiver has
g_i=R_geo_i*f_i/sqrt(eta_eff), eta_eff=sum eta_i*|f_i|^2. Leaving that receiver
fixed while adding the string phase gives

```text
eta_fixed=eta_eff*|sum_i w_i exp(i*theta_i)|^2,
w_i=eta_i*|f_i|^2/eta_eff.
```

This is a mode-overlap calculation, separately checked by projecting the
full covariance. For k=4, eta_eff=0.0448826810 and eta_fixed=0.0448379413.
At s=0.8 the detector/reference negativity drops from 0.1231910557 to
0.1230736567. Rephasing the receiver recovers the complete reflected-mode
negativity. No entanglement was lost from the full reflected subsystem by
the phase rotation; some became inaccessible to that one fixed mode.
An ideal matched receiver is not a demonstrated local detector apparatus.

## Reference Invariant Correlation Relation

For the squeezed packet and reference, z_i=<a_R*b_i> equals
R_i*f_i*sinh(s)*cosh(s). Form the unwrapped phase theta_obs of z_i divided
by its calibrated input factor and R_geo. For the frozen four energies,
the unit vector

```text
c=(-0.4150206950, 0.7718903532, -0.4684909693, 0.1116213111)
```

annihilates (1,E,p). The conditional relation is therefore

```text
sum_i c_i*theta_obs_i = sum_i c_i*2 Im log Gamma(1+i*p_i/k).
```

It cancels unknown constant, time-origin and radial-origin phases. The
right-hand side is 0.1079090254, 0.03159849559 and 0.005697703222 radians at
k=2,4,8 respectively. Extracting the left side from covariances agrees to
8.327e-17. Because c is not integer-valued, this is a LOCAL UNWRAPPED phase
relation: phases modulo 2*pi without branch tracking are insufficient.

The challenges are decisive. Adding receiver dispersion 0.04*c_i shifts the
closure by exactly 0.04 radians. A coherent classical transfer experiment
gives the same phase closure. An entanglement-breaking environment retains
it even though negativity is zero. Therefore this is a calibrated transfer
constraint, not an entanglement witness or distinctive quantum-gravity
signature. High-energy reflection is tiny, so arithmetic accuracy is not
measurement precision. No detection significance has been forecast.

## Reproduction and Decision

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/cigar_channel_constraint.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_cigar_channel_constraint.py -v
```

Seven focused tests and the combined 13 selected channel/packet tests pass;
the full project suite was not run. The report is exclusive-create and exact replay
uses NumPy 1.26.4, SciPy 1.11.4, SymPy 1.12. Direct Ricci versus reduction,
covariance versus two-mode analytic spectrum, and projection versus overlap
provide separate computational checks, not external scientific review.

Report SHA256:
`81c4bd95b2bcc546ab98933729661e4269e076fd38a0d702c67f763ff011e547`.
It pins the script, imported probe script, protocol and previous report.
The three new PDFs total 805308 bytes; receipts include versioned URLs,
lengths, retrieval times and hashes. Extracted texts are retained alongside
the report. No large datasets, package installs or 32-worker scans were used.

Close this independent thermal-port, phase-only entanglement lane: more
phase grids cannot reveal a change that is forbidden by its local-unitary
equivalence. To progress toward the full goal, next qualify a genuinely
connected interaction in the physical tensor sector. First determine the
polarization selection rules; do not equate the previously checked scalar
coset three-point coefficient with a physical tensor scattering amplitude.
Locate a source-backed on-shell connected amplitude and its Lorentzian
prescription before claiming non-Gaussian correlations or information
transfer. If that input is unavailable, report the exact missing input and
compare a tractable holographic interaction model; do not invent a phase
deformation and call it new dynamics. Global-state and finite-time
preparation questions remain explicit open requirements.
