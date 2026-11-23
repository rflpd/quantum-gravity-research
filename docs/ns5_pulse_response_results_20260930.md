# Finite NS5 Pulse Backreaction Results

September 30, 2026. Two specified coherent tensor pulses give a nonzero
mixed classical dilaton/geometry response in the retained NS5 model.
The coefficient converges, agrees with full nonlinear evolution at small
amplitude, and survives a different integral formulation. This is an
executed classical backreaction benchmark, not a quantum four-point
function, entanglement prediction, observational discovery, or new theory.
The broad goal remains open.

## Model and Boundary Meaning

The parent action is the checked two-derivative NS5 singlet reduction.
In ds^2=-exp(2rho) du dv, define X=exp(-2phibar), Y=rho-phibar and
phibar=phi-phi0. A constant phi0 is absorbed into the action normalization;
X=O(1) does not assert a strong physical string coupling. Length units are
L=sqrt(k*alpha'), with L=1 in this calculation.

The evolution equations derived from the covariant equations are

```text
X_uv=-exp(2Y),
Y_uv=-q_u*q_v/4,
q_uv=-(X_u*q_v+X_v*q_u)/(2X).
```

The two constraints C_u=X_uu-2Y_u*X_u+X*q_u^2/2 and its v counterpart
obey d_v(C_u)=d_u(C_v)=0 on evolution. All component equations, constraint
propagation and the scalar mass identities were verified symbolically.

This is not the minimally coupled matter of
[Callan et al.](https://arxiv.org/pdf/hep-th/9111056v1), equations 1-5.
Their matter term omits the exp(-2phi) factor that our NS-NS tensor has.
In particular Y=0 cannot be imposed throughout our interacting solution
where q_u*q_v is nonzero. The source is archived with version and hash;
its original evaporation discussion is not imported as a current result.

The domain is the exterior characteristic diamond 0<=u,v<=0.5, outside
the vacuum horizon. Set rho=0 on both initial null segments, so their
coordinates are affine with a fixed corner normalization/boost. The vacuum
is X0=1-U*V with U=2exp(u/sqrt(2))-1 and V=1-2exp(-v/sqrt(2)).
The final endpoint is specified by the intersection of rays anchored at
the stated affine boundary labels, not by an arbitrary coordinate point
chosen differently in each run.

The incoming data are q(u,0)=a*f(u), q(0,v)=b*f(v). The smooth bump f,
supported in (0.1,0.4) and normalized to one, is defined in the frozen
protocol. Constraints require (log X)''=-q'^2/2 on those boundaries;
they were integrated, not replaced by vacuum X. The latter invalid
replacement has a maximum constraint defect 0.0992201 for a=0.02.

This is a well-specified classical characteristic initial-value problem.
It is NOT yet a variational boundary scattering problem: the null
gravitational boundary action, quantum state and canonical source/receiver
normalization have not been constructed.

## Mixed Response

Let f1=partial_a q and f2=partial_b q at zero amplitude. They solve the
linear wave equation on X0. The mixed geometry obeys

```text
(Y_ab)_uv=-(f1_u*f2_v+f2_u*f1_v)/4,
(X_ab)_uv=-2exp(2Y0)*Y_ab,
```

with zero mixed initial data. Causal cell integration gives the following
dimensionless endpoint values:

| Grid N | X_ab | Mixed mass, east path | Interior constraint norm, worst full run |
|---|---:|---:|---:|
| 128 | 0.01327414247 | 0.003625437080 | 2.5233e-4 |
| 256 | 0.01327413533 | 0.003625432157 | 6.3421e-5 |
| 512 | 0.01327413354 | 0.003625430926 | 1.5872e-5 |

The scalar mass function is m=X+exp(-2Y)*X_u*X_v, equivalently
X-(grad X)^2/(4X) in these units. Its sourced derivatives were derived,
not assumed. Integrating the mixed mass flux along the two different
boundary paths disagrees by only 1.488e-10 at N512. A separate geometric
mass evaluation agrees with their mean to 6.291e-10. These are normalized
local mass responses, not ADM masses inferred from data.

Sixteen full nonlinear cases cover the frozen three grids, two amplitudes,
relative signs, vacuum and a parity control. At N512,

```text
[X(a,a)-X(a,-a)]/(2a^2)
  a=0.02: 0.01326553099
  a=0.01: 0.01327198232.
```

The difference from X_ab drops from 8.603e-6 to 2.152e-6 when the amplitude
halves, consistent with the leading a^2 contamination. Cancelling that
term using the stored pair yields 0.01327413277, within 7.789e-10 of the
mixed calculation. This uses the preselected amplitudes, not a fitted scan.
The endpoint scalar effect at leading mixed order is a*b*X_ab, not X_ab
itself; a=b=0.01 therefore gives about 1.3274e-6 for that term alone.

The minimum X across all full runs is 1.40285, and the nonlinear solver
needed at most four iterations per characteristic diagonal. Vacuum endpoint
error is 2.008e-8 on N512. The global q -> -q parity check is exact to
stored arithmetic. The nonlinear mixed mass also approaches the perturbative
value with decreasing amplitude, but is more sensitive to endpoint numerical
derivatives; it is retained in the report rather than advertised at the
precision of the independently integrated linear mass flux.

## Different Integral Formulation

The audit solves for psi=sqrt(X0)*q using

```text
psi_uv+W*psi=0,
W=X0_u*X0_v/(4X0^2)-X0_uv/(2X0).
```

The transformation is checked symbolically. A Volterra integral equation
with nodal trapezoidal quadrature replaces characteristic diamond updates.
First derivatives come from differentiating the integral equation, not
finite differences of the main wave field. Seven iterations suffice.

At N512 the integral result is X_ab=0.01327413402. Its difference from
the main solver is 4.716e-10, or 3.553e-8 relative; the discrepancy decreases
by about four when N doubles. It shares only the prescribed geometry and
pulse with the primary wave calculation, not its evolution or mixed-source
integration routine. This is an independently formulated numerical check,
not external scientific review or a proof of exact continuum error.

## Scientific Interpretation

The nonzero coefficient means that, for these phase-coherent real boundary
profiles, the geometric response is not the sum of responses obtained by
treating each pulse separately. It is consistent with ordinary classical
stress interference and gravitational backreaction in the specified action.
An incoherent ensemble can average a mixed a*b contribution away. A nonzero
classical cross response is not evidence for entanglement or quantum gravity.

The next target is the nonlinear response of the tensor itself through
this induced geometry, together with canonical boundary normalization and
a specified quantum state. A third-order field response is a possible
route toward a tree-level connected four-point object, but the source and
state mapping must be derived before using that label. No in-out amplitude,
state-dependent noise kernel, entropy change or string correction follows
from the present coefficient.

Classical numerical convergence is also not string-theory error control.
The large-k, weak-coupling and local derivative/energy conditions still need
to be bounded for a physical preparation. The compact bump is not strictly
band limited, and finite-boundary data are not an asymptotic mass-shell
packet construction. No stable global NS5 equilibrium is assumed or proved.

## Reproduction

Eight focused tests pass. Both reports replay exactly; code and protocol
hashes are pinned. The full project test suite was not run. Independent
full runs used at most eight processes, each with one numerical thread;
only compact summaries were stored. All launched jobs are terminal.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/ns5_pulse_response.py --verify --workers 8
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/audit_ns5_pulse_integral.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_ns5_pulse_response.py -v
```

Report SHA256:
`14b09cf113d00ee16d70fbfff02015fcc0ef8f114296d084070c897c4aa9b159`.
Integral audit SHA256:
`016e4f6382bbc04590b6ca52df55de2bab8b3d5ed78e96f4951fcd85a38c54bb`.
The new CGHS PDF is144144bytes, with SHA256
`3a239311da3b2b4de86f74899989f170789705f9c9e562b1886eb6c1c32532d9`.
Reports and source text are in `data/derived/ns5-pulse-response-v1`;
the source PDF and receipt are in `data/raw/ns5-pulse-response-v1`.
Close further refinement of this adequate classical benchmark.
