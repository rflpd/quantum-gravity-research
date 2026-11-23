# NS5 Canonical Data and Backreaction Flux Results

September 30, 2026. The finite NS5 pulse problem now has an explicitly
derived bulk symplectic current and a tested four-direction linear canonical
completion. The original two-amplitude family is isotropic, not a complete
quantum-mode phase space. On a pulse-backreacted background the tensor-only
current does not conserve its integrated flux; metric/dilaton contributions
restore conservation. These are classical consistency results within the
existing action, not a quantum channel, entanglement result or new physics.

## Action and Variational Check

Keep the conventions of [the pulse calculation](ns5_pulse_response_results_20260930.md):
L=1, X=exp(-2phibar), Y=rho-phibar, ds^2=-exp(2rho)du dv, and overall action
coefficient C. In the fixed null chart, the covariant density divided by C is

```text
L_raw = 4X rho_uv - 2X_u X_v/X + 2exp(2Y) + X q_u q_v.
L_1   = -2(X_u Y_v + X_v Y_u) + 2exp(2Y) + X q_u q_v.
L_raw = L_1 + partial_u B^u + partial_v B^v,
B^u = 2X Y_v-X_v,   B^v = 2X Y_u-X_u.
```

The exact divergence is verified, not discarded without a record. Variation
of L_1 gives the three prior evolution equations. Conformal variation does
not supply the uu/vv constraints: these remain imposed independently via the
parent constrained initial-value problem. This is not a substitute for a
complete gauge-fixed gravitational path integral.

The symplectic potential densities, divided by C, are

```text
theta^u(delta) = -2Y_v deltaX - 2X_v deltaY + X q_v deltaq,
theta^v(delta) = -2Y_u deltaX - 2X_u deltaY + X q_u deltaq.
omega(delta1,delta2) = delta1 theta(delta2)-delta2 theta(delta1).
```

The parent covariant potential, restricted to conformal variations, reduces
to theta^u_cov=2X(delta rho)_v-2X_v delta rho-2X_v deltaX/X+X q_v deltaq,
and the corresponding v expression. Both satisfy theta_cov=theta+delta B.
Thus this particular integration by parts changes no bulk omega. All these
identities, and the general off-shell identity

```text
partial_mu omega^mu = sum_i [(delta2 E_i)delta1 field_i
                            -(delta1 E_i)delta2 field_i],
```

vanish symbolically after subtraction. Conservation follows for tangent
solutions of the linearized equations. The gravity and matter split is a
convention for this representative; the checked total is the relevant bulk
current. Separate pieces are not separately invariant entropies or energies.

This uses the variational framework described by
[Harlow and Wu](https://arxiv.org/html/1906.08616v3), especially section 2.2
and equations 2.23-2.27 of the PDF. That paper explicitly excludes null
boundaries. [Shi et al.](https://arxiv.org/html/2008.10551v2), section V,
discuss null boundary/corner qualifications in Einstein gravity. Neither
source supplies our NS5 boundary action; the displayed model-specific
identities are local derivations. A spacetime-exact ambiguity in the
potential can still affect corner data. No general null boundary action,
corner quantization or gauge quotient is claimed here.

## What the Incoming Amplitudes Mean

The original family specifies q(u,0)=a f(u), q(0,v)=b f(v), fixed corner
data and the separately constrained geometry on each initial segment.
On v=0 every field is independent of b; on u=0 every field is independent
of a. Hence the pullback Omega(partial_a,partial_b) vanishes on both
segments, even at finite amplitudes. At the zero-pulse background the same
fact is immediate from the scalar flux.

The family is isotropic: its restricted two-form has no inverse. This does
NOT establish a Poisson bracket for arbitrary extensions of a,b off that
family, forbid entanglement between two independent modes, or prove their
quantum state is classical. It establishes that a and b alone cannot be
treated as a complete conjugate pair or used to specify a two-mode covariance.

Add g(s)=(s-0.25)f(s)/0.3 on each initial segment. At zero background q,
first-order metric/dilaton variations vanish. The scalar pairing is

```text
Omega(f,g)/C = integral ds X0(s) [f'(s)g(s)-g'(s)f(s)]
             = -integral ds X0(s) f(s)^2/0.3 = -A.
A_u = 0.6902161230328981,
A_v = 0.48466182502389915.
```

Independent adaptive quadrature gives estimated errors below 4.47e-14.
The four real profiles (f_u,-g_u/A_u,f_v,-g_v/A_v) have Gram matrix
Omega/C=diag(J,J), J=[[0,1],[-1,0]]. This is a real symplectic basis for
the selected subspace, not a preferred complex structure or a vacuum.
Positive frequency and the quantum state remain choices to justify.

Multiplying the complete source-free action by C leaves the classical
equations unchanged but gives Omega=C Omega_0 and inverse proportional to
1/C. Therefore the classical pulse response does not determine the absolute
quantum scale hbar/C. It can be supplied by a physical string background
and normalization; it cannot be inferred by refining the existing grid.

## Linear Propagation

All four profiles were propagated on the exact prior vacuum. With the
current convention, the incoming sum is the bottom plus left flux; the
future sum is top plus right. The two future null segments together, not
either segment individually, form the comparison surface.

| N | Future Gram error against analytic diag(J,J) | Future minus discretized incoming flux |
|---|---:|---:|
| 128 | 1.91145e-3 | 1.65910e-7 |
| 256 | 4.78192e-4 | 4.15370e-8 |
| 512 | 1.19569e-4 | 1.03880e-8 |

The larger error is chiefly midpoint/finite-difference error in the initial
profile normalization, not dynamical nonconservation. Both errors converge
approximately quadratically. At N512 the original f_u/f_v pairing on the
top and right is +0.02023170762 and -0.02023171071; their sum is -3.09e-9.
Their exact initial pairing is zero. A single future segment can therefore
mislead even before backreaction is introduced.

## Nonlinear Background Check

Nineteen full nonlinear cases used up to 16 processes, one numerical thread
each. Tangents at a=b=0.02 were obtained by centered amplitude differences
with epsilon=1e-5. A second epsilon=5e-6 at N256 checks differentiation
sensitivity. No original pulse report or solver was modified.

For each edge the current includes gravitational terms, the usual scalar
term at the background X, and the additional variation of X in X q' deltaq.
The full incoming flux is exactly zero. The summed future fluxes are:

| N | Metric/dilaton contribution | Full matter contribution | Total |
|---|---:|---:|---:|
| 128 | +9.7037137e-5 | -9.7356084e-5 | -3.1894743e-7 |
| 256 | +9.7034814e-5 | -9.7115044e-5 | -8.0230133e-8 |
| 512 | +9.7035656e-5 | -9.7054722e-5 | -1.9066392e-8 |

At N512, omitting deltaX from the matter potential alone changes its result
from -9.70547e-5 to -1.09802e-4. Including deltaX but dropping the entire
gravity contribution still leaves a discrepancy about 5,090 times the full
residual. Refinement distinguishes the persistent omitted contribution from
numerical error. Halving epsilon at N256 changes the total by 2.263e-9.

This does not prove that independent propagating gravitational oscillators
must be added in two dimensions. The geometry can be constrained and its
effect may instead enter the properly reduced or dressed matter symplectic
structure. It does rule out simply reusing the bare fixed-background scalar
current for this backreacted family without such a derivation.

## Next Scientific Step

The missing bridge is now more specific. Compute the cubic tensor response
using complete real canonical input directions and the constraint-induced
geometry, retaining C symbolically. Derive the reduced boundary/source
prescription and state explicitly which response observable is being
computed. A derivative of initial data is not automatically a derivative
with respect to a source added to the action.

Only after specifying a state and canonical source/receiver map should that
response be related to a retarded quantum correlator. A time-ordered or
symmetrized four-point function requires additional information; a nonzero
classical coefficient is not an entanglement witness. Actual string control
also still needs weak coupling, derivative bounds and a physical packet
preparation. Do not repeat this flux grid or claim the broad goal complete.

## Reproduction and Provenance

All nine frozen acceptance checks pass; no threshold changes or failed
numerical reports. Seven new tests and all 22 selected NS5 tests pass.
The report replays exactly in the original NumPy1.26.4/SciPy1.11.4/SymPy1.12
environment. The full project suite was not run. All launched jobs finished.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_symplectic_flux.py --verify --workers 16
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_ns5*.py' -v
```

Report: `data/derived/ns5-symplectic-v1/report.json`, SHA256
`69e9027e636265e0bc5c5155799fb72041595f8df0fde5793da54025e0dd1ba7`.
Script SHA256:
`545d7c79064a56313d1fa79e74bd0164e71a695111da5573ed960ac0bf7b8ece`.
Protocol SHA256:
`99450291262c8eab2c67e5d5bf063f0295249a42d1179341db4d456492e36f7a`.

Two versioned source PDFs total 1,204,066 bytes. Individual receipts with
UTC retrieval times are under `data/raw/ns5-symplectic-v1`; extracted source
texts are beside the report. PDF SHA256 values:

- 1906.08616v3: `f6d2a2d868f0f46bd54d68dd305b88e3f1cf19a1a977ebcb10b42cf748cb22a0`.
- 2008.10551v2: `696ece474bacb8089cc9533eef01a901ee9f6ea8a07aa253e145652cfec95249`.
