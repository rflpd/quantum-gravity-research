# Complete sampled bank coefficients and the actual angular source kernel

2026-10-25. Continuation of the same bounded physical-prescription cycle.
The full quantum-entropy reconstruction goal remains active and incomplete.

## New result and its scope

The missing preparation boundary functional B has been evaluated for the
four original source/energy cases. Combined with the preserved initial
face J, it gives the complete sampled occupied-Poincare-bank half-vertex
V=J+B. Together with the previous opposite-bank result, both banks now
have explicit sampled coefficients. All ten prospective gates pass.

The actual finite source also now has an explicit two-angle modular
transfer representation. Internal review connects it to the paper's
sinh modular window using the midpoint of the two endpoint angles while
retaining their relative angle inside the two-field operator. It keeps
the same source and reference; it does not silently replace the finite
collar by a point-local primary. This construction has a stated scalar
finite-transfer scope. The full physical gravitational cut remains open.

These are substantive subcalculations within the existing model. No
novelty, empirical anomaly, complete entropy match or unification result
is established.

## Occupied-bank numbers and checks

The [prospective protocol](holographic_bulk_occupied_bank_protocol_20261025.md)
and [unchanged scientific implementation](../scripts/holographic_bulk_occupied_bank.py)
use original ket47 and reflected-bra83, E=1,3, original w/heat/cap,
q=+E, AdS radius1 and kappa=1. Restore an overall sqrt(kappa).
The original center measure weights are metadata, not factors in these
individual b,b attachments. The known phase is exp(i E bx).

The [first report](../data/derived/holographic-bulk-occupied-bank-v1/report.json)
records eight parallel tasks, ten passing gates and2.955264seconds.
The independent symbol controls compare triangle radial integration
against the old full derivative/moment representation at13 fixed momenta.
The maximum coarse/fine differences are2.174e-9 for B and2.354e-9 for V.
These are finite-resolution diagnostics, not certified total errors.

| Source / E | Occupied beta | Re B | Re V=Re(J+B) | B/V, same phase |
| --- | ---: | ---: | ---: | ---: |
| ket47 / 1 | -1 | .0101688127 | .0145997549 | .69651 |
| ket47 / 3 | -1 | .0270896902 | .0471566742 | .57446 |
| reflected bra83 / 1 | +1 | .0000087700 | .0038082290 | .002303 |
| reflected bra83 / 3 | +1 | .0000162325 | .0039076520 | .004154 |

The full complex numbers and three separate B components are saved.
The ratios describe these coefficients only, not the fraction of the
research goal completed. For ket47 the boundary term materially changes
the coefficient. For bra83 it is much smaller and arises from stronger
cancellation. The cancellation ratio sum|B_j|/|B| reaches about1.41e7;
JSON output digits must not be interpreted as certified residual digits.
Momentum tails, uniform interpolation and roundoff remain uncertified.

The [numerical review](holographic_bulk_occupied_bank_numerics_review_20261025.md)
accepts the triangle kernels, Fourier/reflection signs, normalization,
retrieval of the old J and the saved scope. It also derives the exact
full-plane zero B for an unmasked isotropic Gaussian, keeping the original
radial symbols. Its angular integral is a total radial-momentum derivative.
Writing the actual cap source as Gaussian plus cap deformation therefore
expresses B as two mixed terms and a quadratic cap-deformation term.
This explains a cancellation mechanism without removing the actual cap.
The zero is not a claim that either unmasked half-bank vanishes.

### Provenance repair without changing the scientific calculation

The review found that the original manifest omitted a directly used
quadrature helper, and its internal timeout did not interrupt the symbol
stage. The original completed time was within budget, but those limitations
are preserved rather than retrospectively erased.

A separate [prospective replay protocol](holographic_bulk_occupied_bank_replay_protocol_20261025.md)
authorized only the same eight tasks with the unchanged algorithm and
thresholds. It captured the missing helper before execution and used an
external whole-process timeout. The
[replay report](../data/derived/holographic-bulk-occupied-bank-replay-v1/report.json)
again passes all ten gates. The
[reproducibility audit](../data/derived/holographic-bulk-occupied-bank-audit-20261025/replay-audit.json)
finds every saved numeric array exactly equal across both executions,
including both symbol tables. All15 pre-execution file hashes still match.
The two computation times sum to5.908767seconds; their artifacts and
the initial audit occupy about2.39MB. This supplies a separate complete
direct-dependency receipt; it does not alter the first run's manifest.
The replay is verification, not additional scientific evidence or cases.

## Faithful modular placement of the same source

The [angular-source construction](holographic_bulk_modular_source_kernel_20261025.md)
pushes the full density s_b=N z^(5/2)(-w')f_b into the Euclidean AdS
Rindler chart. The interval radius remains a=tan(pi/8). Each source
Q_b expands with the same b in both endpoint densities, followed by the
original center integration. The fixed C0 and normal contact remain.

The [independent assignment review](holographic_bulk_original_modular_assignment_review_20261025.md)
accepts the scalar transfer insertion, normalized action tangent with
its minus sign and the cosh modular derivative. It supplies the more
direct next window:

```
theta_bar=(theta_>+theta_<)/2, Delta=theta_>-theta_<,
Q_12=Phi_E(Delta/2,Y_>) Phi_E(-Delta/2,Y_<)/sqrt(2),
delta K=-integral db J(b) integral dnu_b(1)dnu_b(2)
          integral ds W_theta_bar(s) alpha_s(Q_12)
          + fixed-reference/normalization identity terms.
```

Both endpoint angles are actual transformed scalar coordinates. Their
midpoint is not the source-center angle. The relative imaginary-time
separation survives the common real modular flow. Angle-pi support is
retained through the angular transfer kernel; it is not deleted as if
it invalidated Euclidean angular quantization. Full Killing flow and
one-sided flow are distinguished before forming the reduced insertion.

The source measure is positive rho drho du dtheta. For oriented forms,
the chart determinant with rows(z,x,y), columns(rho,u,theta) is
-rho z^3; that sign must be retained. The independent review catches
this orientation qualification. The parent's
[exact chart report](../data/derived/holographic-bulk-modular-chart-v2/report.json)
passes thirteen algebra/input checks in1.267seconds, including the full
pulled-back metric, generator, angle and volume derived from that metric.
An earlier direct unsimplified Jacobian determinant calculation was
interrupted; its script, candidate and
[failure record](../data/derived/holographic-bulk-modular-chart-v1/failure.json)
remain unchanged. Its interrupted result is not counted as a pass.

The review gives an explicit two-endpoint stress commutator and the
source-contracted residual accounting in A12–A17, retaining source
metric variations, the free-mode compensator, RT charge, stress-volume
term and ordered-window contacts. The key remaining construction is
the physical gravitational cut and constrained initial bracket for this
transported insertion. The scalar transfer argument does not supply it.

The completed additional challenge establishes a concrete domain limit.
For a thermal scalar mode, one separate shifted contraction contains
exp(p Delta/2)/(2p) at high p. A common i0 label does not make that
out-of-strip contraction a continuum distribution. The review therefore
qualifies its A12–A13 at a common finite regulator.

The complete ordered transfer has instead the spectral factor

```
exp[-(2pi-theta_>)h_i-Delta h_k-theta_< h_j].
```

Combined with the modular-log multiplier, this supplies damping in
transferred energy, with margin at least2atan(d/a), d=GAP/2. The review
also derives all four thermal two-scalar frequency channels for the
fully W-integrated stress commutator: each has exponential high-frequency
rates controlled by the actual endpoint angles. This is a useful UV
exponent result. It does not bound the common-energy/trace factors, the
infrared, or the selected fold diagram.

The new [oriented-fold kernel](holographic_bulk_modular_fold_spectral_20261025.md)
is independently accepted at the same finite cutoff. With the explicitly
declared metric/scalar modular-frequency conventions and F_theta=W_hat,

```
L_theta(nu,omega)=[F_theta(nu)-F_theta(omega)]/[i(nu-omega)],
L_theta(omega,omega)=F'_theta(omega)/i,
L_theta(0,0)=i(theta-pi).
```

This evaluates the actual oriented time fold, including negative s,
without replacing either endpoint angle. At fixed nu it decays only
as1/|omega|, so the standalone modular-log damping cannot be assigned
to that bare selected diagram. This does not prove divergence of the
actual source-contracted term; it identifies which inference would be
invalid. Preserve the common regulator through the endpoint, modular
and fold integrations and the source/contact completion. Establish a
limit only for the intended assembled quantity. Both internal reviews,
including this supplement, have been completed and read in full.

## Next required comparison

Use the accepted two-endpoint source window and differentiate its same
regulated contour insertion, including both endpoint rows and the
scalar inverse. Supply the physical metric cut and constrained initial
bracket on that common regulator. Then assign and assemble the source
and contact pieces in the original mean cap/fold residual once, retaining
both RT and volume; only afterward test its continuum limit.
Do not repeat the passed bank campaigns, replace their source by the
Gaussian control, truncate its complementary angular part, or identify
the free mode kernel with the full physical metric inverse by fiat.

The actual D_EL-Omega(M_phys,R_phys) has not been evaluated. The full
selected published volume AND surface, matter feasibility/completion,
state dictionary qualifications, renormalization and unfitted full
entropy comparison remain required. The application goal stays active.
