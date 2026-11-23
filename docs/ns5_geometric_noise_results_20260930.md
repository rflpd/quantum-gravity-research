# NS5 Geometric Fluctuation Result and Failed Tail Gate

September30,2026. This batch derives and evaluates a leading, centered
matter-induced fluctuation of the mixed geometric scalar A=R+2box(phi).
It advances beyond a field covariance to an equation-linked geometric
correlation. The high-frequency acceptance gate FAILED and is retained.
The reported numerical coefficient is provisional, not an accepted
low-frequency prediction, a discovery, or complete quantum gravity.

The preceding goal turn made progress by constructing and checking the
linear exterior reference state. This turn implements a new quadratic
observable, checks independent contractions, and identifies ultraviolet
sensitivity that changes the next action. The broad goal remains active.

## Artifacts

- Protocol: `docs/ns5_geometric_noise_protocol_20260930.md`.
- Script: `scripts/ns5_geometric_noise.py`.
- Tests: `tests/test_ns5_geometric_noise.py`.
- Report: `data/derived/ns5-geometric-noise-v1/report.json`.
- Source PDFs and receipts: `data/raw/ns5-geometric-noise-v1/`.
- Extracted papers: `data/derived/ns5-geometric-noise-v1/`.

Report SHA256:
`0066900d5097fb1d57b8c095b882861061aa6fd5a034c51ae925c6174c5e7ea8`.
Script SHA256:
`ff9f77bfcdf904db19b13de86234a2bc423fa411798547d9ebdd5067ebdb0592`.
Protocol SHA256:
`020b8f591e04b308f7688606d5d656be38acefa679d24af85777ac7df9df363f`.

The parent exterior-state report and recursive inputs are hash checked.
NumPy1.26.4, SciPy1.11.4, SymPy1.12; four box workers, one numerical
thread each. All eigenmodes of each regulated box were included, up to9599.
Pair matrices were processed in blocks; eigenvectors were not archived.

## Geometric Observable

The already verified retained metric equation is

```text
R_ab + 2 nabla_a nabla_b phi = (partial_a q)(partial_b q)/2.
```

Its trace gives A=R+2box(phi)=(dq)^2/2. This is not the Ricci scalar alone,
black-hole mass, horizon area or a boundary entanglement entropy. On the
vacuum background, phi=-log(X)/2, rho=log(f)/2, and

```text
A0 = exp(-2rho) [-2 rho_xx+2 phi_xx] = 0.
```

Hence the linear gravitational perturbation delta A is invariant under an
infinitesimal coordinate transformation: its change is Lie_xi(A0)=0. A
background smearing function and volume element suffice at this order,
since their linear changes multiply A0. This is a leading perturbative
statement, not a construction of an all-orders relational observable.

In the anchored null chart the same equation reads

```text
A = 8 exp(-2rho) Y_uv
Y_uv = -q_u q_v/4
A = -2 exp(-2rho) q_u q_v.
```

Thus it agrees with the independently established characteristic equations.
Homogeneous vacuum metric/dilaton perturbations have delta A=0 at this
order. This particular projected observable does not require us to invent
the full retarded inverse for the constrained gravitational system.

Let a(t) and b(x) be normalized smooth bumps proportional to
exp(1-1/(1-z^2)), |z|<1, on t=.38+.12z and x=-.08+.12z.
For L=1 define

```text
Z = integral dt dx f(x) a(t)b(x) = .4601751292486843
G = integral dt dx sqrt(-g) a(t)b(x) A(t,x)/Z.
```

The unshifted rectangle lies strictly inside the earlier characteristic
diamond: u spans approximately[.04306,.43277], v spans[.14702,.41007].
Its time-translated correlations use the same stationary exterior state;
not every translated rectangle remains inside that original finite diamond.
No quantum stress distribution is restricted to a sharp null segment.

## Quantum and Renormalization Scope

At leading matter-induced order the centered observable is

```text
Delta G = (2Z)^-1 integral dt dx a(t)b(x) :[q_x^2-q_t^2]:
epsilon = hbar/C.
```

Normal ordering here is relative to the previously qualified linear ground
state. For the same classical quadratic operator, changing the subtraction
adds local c-number terms on the fixed background; these cancel from
centered connected covariance. This does NOT supply the renormalized mean
stress or imply zero physical vacuum polarization. Dependence of those
local terms on induced geometry, matter self-energy, omitted fields and
higher derivative operators belong to higher or additional corrections
that are not computed here. No full interacting NS5 state is established.

The perturbative interpretation is: q is of order sqrt(epsilon), the induced
delta A is of order epsilon, and its leading connected covariance is of
order epsilon^2. The classical background has not been shown to solve the
complete semiclassical mean equations. Its mean correction must be treated
separately; using the leading classical geometry for this leading covariance
is not a proof of global semiclassical stability.

[Hu and Verdaguer, 0802.0658v1](https://arxiv.org/pdf/0802.0658v1),
equations3.6,3.11-3.16, explain centered stress noise, cancellation of
c-number counterterms, the distributional meaning of smearing, and the
distinction between intrinsic and induced metric fluctuations. Their
four-dimensional metric propagator and conserved-source assumption are
NOT imported into our dilaton-coupled two-dimensional model. Our projected
geometric relation above is derived from the retained equations instead.
This paper establishes prior art for the framework, not novelty for us.

## Joint Metric and Dilaton Noise Constraint

With the common action normalization C suppressed, define

```text
T_ab = X [q_a q_b - g_ab (dq)^2/2]
J_phi = X (dq)^2 = 2 X A.
nabla^a T_ab = J_phi partial_b phi.
```

For two generic linear solutions a,b, the polarized static components are

```text
T_tt[a,b] = T_xx[a,b] = X(a_t b_t+a_x b_x)/2
T_tx[a,b] = X(a_t b_x+a_x b_t)/2
f J_phi[a,b] = X(-a_t b_t+a_x b_x)
a_tt = a_xx+(X'/X)a_x, likewise b.
```

Both Ward residuals vanish symbolically. Omitting the dilaton source fails:
the static on-shell profile q_x=1/X has
-partial_t T_tx+partial_x T_xx=-X'/(2X^2), equal to -1/4 at x=0.
The Ward check is an analytic continuum check, not an estimate of the
finite lattice's differential residual.

For centered fluctuations t_ab and j_phi, form the JOINT connected noise
matrix N_TT,N_JT,N_TJ,N_JJ. Away from contact prescriptions, and as smeared
Wightman-distribution identities with a compatible Wick prescription,

```text
nabla_x^a N_(T_ab,T_cd)(x,y)
    = partial_b phi(x) N_(J,T_cd)(x,y)
nabla_x^a nabla_y^c N_(T_ab,T_cd)(x,y)
    = partial_b phi(x) partial_d phi(y) N_(J,J)(x,y)
N_(A,A)(x,y) = N_(J,J)(x,y)/(4 X(x)X(y)).
```

These follow by polarizing the source identity and applying the two Wick
contractions. Treating T noise as separately conserved while discarding J
noise would be inconsistent. The matter trace anomaly can be a c-number
without forcing the fluctuating dilaton source, or A, to vanish. A is not
the trace of the matter stress tensor. These necessary source-consistency
relations are applications of known identities, not a new gravitational law.

[Lombardo, Mazzitelli and Russo, gr-qc/9808048v2](https://arxiv.org/html/gr-qc/9808048v2),
equations9-14 and sectionII, explicitly address dilaton-coupled matter,
nonconservation of its stress alone, and why the trace anomaly does not
determine the complete quantum stress tensor. Their gravitational sector
comes from spherical reduction, not our NS5 truncation. We use the matching
matter-action structure and the warning about incomplete anomaly-only
descriptions, not their approximate Hawking or Newtonian-potential results.

Retarded or time-ordered kernels also acquire contact/variation terms;
the Wightman noise identities do not fix those terms or construct a complete
gravitational susceptibility. This remains a separate acceptance condition.

## Mode Pair and Wick Calculations

Let phi_n be continuum-normalized real box eigenfunctions,
h_n=phi_n/sqrt(2 omega_n X), and expand

```text
q = sqrt(epsilon) sum_n [a_n h_n exp(-i omega_n t)+Hermitian conjugate].
B_nm = a_hat(omega_n+omega_m)/(2Z)
       * integral dx b(x)[h_n' h_m'+omega_n omega_m h_n h_m].
Var(G)/epsilon^2 = 2 sum_nm |B_nm|^2.
```

The factor2 accounts for the two pair contractions, including the diagonal.
The irrelevant common phase from the center of a cancels from |B_nm|^2.
The field-rescaling derivative h_n' includes -f phi_n; it is not simply
phi_n'/sqrt(2 omega_n X). Local cubic splines evaluate both phi and phi'.
This interpolation and the lattice dispersion are part of the regulator.

An independently written spacetime calculation constructs W_ij directly
from first derivatives of the modes, for i,j in{t,x}, and integrates

```text
<G G>_connected/epsilon^2
 = integral dtdx dt'dx' a b a' b'
   [W_xx'^2 + W_tt'^2 - W_tx'^2 - W_xt'^2]/(2Z^2).
```

These are complex squares, not absolute squares. On the E<=8 band of the
B16,dx.02 box (81 modes), the Gauss16/24 pair and direct-Wick routes agree
within1.03e-15 when normalized to that band's variance. They share spatial
eigenfunctions but use different contraction and integration implementations.
This is not an independent full-spectrum calculation. Dropping one cross
Wick term changes the fixture by about5.79%, so the audit detects that error.

For translated receivers the positive-frequency pair measure gives

```text
W_G(tau)/epsilon^2 = 2 sum_nm |B_nm|^2 exp[-i(omega_n+omega_m)tau].
N_G(tau) = Re W_G(tau)
< [G(tau),G(0)] > = 2i Im W_G(tau).
```

Its ground-state spectral relation N_tilde(omega)=sgn(omega)*rho_tilde(omega)/2
follows directly, with rho the Fourier transform of the commutator.
For a source coupled to this same translated observable,
chi_ret=(i/hbar)theta(tau)<[G(tau),G(0)]> gives
N_tilde=hbar*sgn(omega)*Im chi_ret. This is the standard zero-temperature
spectral consistency relation. Because G is time-smeared, it must not be
misidentified with a local metric propagator or a horizon-area response.

## Results and Rejection

| B | dx | Modes | Provisional Var(G)/epsilon^2 |
|---|---|---|---|
| 16 | .02 | 1599 | 417.661171784 |
| 24 | .02 | 2399 | 417.668019835 |
| 24 | .01 | 4799 | 400.465287323 |
| 24 | .005 | 9599 | 395.678462580 |

The B16/24 difference is0.001640%, below1%; the finest dx difference is
1.2098%, below2%. Spatial Gauss48/64 differences are below0.003374%,
below0.5%. Temporal Gauss128/192 maximum absolute difference is1.94e-14;
Fourier spline off-grid error is below6.89e-12, below1e-9.

However, the fine-box variance above PAIR frequency Omega=160 is
4.681209993epsilon^2, or1.18308% of the total. This exceeds the frozen0.1%
gate by a factor11.83. Its value changes by24.54% relative to the finer
result under the last dx refinement. The total's smaller relative change
therefore cannot certify that this high-frequency contribution is resolved.
Pair frequency is omega_n+omega_m, not the single-mode E cutoff of the
earlier linear-receiver batch. Do not compare their tail percentages as if
they used the same observable or cutoff.

The source covariance is a well-defined smooth-smeared distribution in
the continuum model; a failure of this finite-band/tail criterion is NOT
a demonstrated physical ultraviolet divergence. It also does not disprove
the two-derivative theory or string theory. It means the intended
low-frequency numerical prediction has not passed its acceptance test.

For completeness the finest regulated time correlations, divided by
epsilon^2, are

| Shift | Real | Imaginary |
|---|---|---|
| 0 | 395.678462580 | 0 |
| .1 | -92.706823987 | -157.358223259 |
| .25 | 27.285107054 | 18.100278157 |
| .5 | .650431047 | .050251133 |

One-subgap-mode pairs contribute3.902828308 and two-subgap-mode pairs
.017149843 to the regulated variance, approximately0.99% combined. The
earlier14% value belonged to a different, linear observable. Spectral
importance cannot be transferred between observables without recalculation.
These digits identify reproducible regulated outputs, not physical precision.

Restoring units, the leading provisional variance is coefficient times
epsilon^2/L^4. The corresponding rms scale is about19.89epsilon/L^2,
but neither epsilon nor a physical measurement has been specified. The
local string conditions 1/k<<1, g_tip^2/Xmin<<1 and E^2/(k fmin)<<1 still
apply; here fmin=.4013123 and Xmin=1.670320. A tail measured from a
two-derivative lattice is not a bound on all string corrections.

## Verification and Decision

Six new tests and53selected NS5 tests passed. The earlier pairing
roundoff warning remains visible and independently audited upstream.
Passing unit tests is not the same as passing the numerical research gate:
the report has all_checks_pass=false, with tail=false.

```bash
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_geometric_noise.py --workers 4 --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py'
```

The verifier recomputes and compares the entire report before enforcing
acceptance. The executed exact replay reproduced the report and exited1 at
"Geometric noise gate failed; report retained", NOT at a replay mismatch.
No original output or threshold was overwritten to obtain a passing flag.
All batch processes are terminal. The full goal remains active.

The two archived primary PDFs total885388bytes. Their SHA256 values are
`945e599652f0edbd34185cda19752dbf8ca5e5c4a49fbd065be7ae4e6869706c`
for gr-qc/9808048v2 and
`e943e162a71fe4c9b59148a0791af5fa8dde8c2385172ed7b6981278f8f33686`
for0802.0658v1. Receipts include versioned URLs and retrieval times.

Next derive and test a continuum high-frequency tail estimate for this SAME
observable, instead of widening the box scan or loosening its cutoff gate.
The leading traveling-wave asymptotic q_E~exp(+/-iEx)/sqrt(4pi E X)
suggests that opposite-moving pairs dominate. Writing Omega=E+E' and
delta=E-E', and bX_hat(delta)=integral dx [b(x)/X(x)]exp(i delta x),
the leading opposite-channel continuum variance density is

```text
dV_UV/dOmega ~ |a_hat(Omega)|^2/(32 pi^2 Z^2)
              * integral_-Omega^Omega ddelta (Omega^2-delta^2)
                                           |bX_hat(delta)|^2.
```

This is a derived leading asymptotic to challenge, NOT an executed audit or
an error bound. It assumes both constituent energies large; small-energy
corners, potential-dependent phase/derivative corrections and same-direction
pairs need explicit treatment. Compare it with continuum radial solutions
in a fixed overlap band and bound the remainder before claiming a resolved
tail. Keep the original failed report immutable. Only then revisit a
qualified geometric prediction and its novelty/degeneracy assessment.
