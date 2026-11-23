# Cap-preserving wall: results and next calculation

Previous turn classified PROGRESS: state-tangent convergence reviewed and
tested. This turn derived and tested the nonradial canonical wall moments
needed by that same cap regulator. Full objective remains ACTIVE.

## Evidence

- [Argument](holographic_bulk_cap_wall_argument_20261012.md): general
  Schwartz-profile stress moments, virial identity, nonzero curl, necessary
  zero-momentum metric data and nonzero-mode tensor constraint solution.
- [Frozen protocol](holographic_bulk_cap_wall_protocol_20261012.md),
  [script](../scripts/holographic_bulk_cap_wall.py) and
  [main report](../data/derived/holographic-bulk-cap-wall-v1/report.json).
  Six of seven gates pass. Zero-flux error2.57004e-8 fails1e-8. Full fresh
  replay matches and exits1 for the preserved scientific failure.
- [Separate refinement protocol](holographic_bulk_cap_wall_refinement_protocol_20261012.md),
  [script](../scripts/holographic_bulk_cap_wall_refinement.py) and
  [report](../data/derived/holographic-bulk-cap-wall-refinement-v1/report.json).
  Seven gates and full fresh replay pass; terminal exit0.
- Four cap-wall tests pass: three formula checks and a separate post-review
  end-to-end unfiltered Gaussian pipeline control. Eleven preparation,
  wavepacket and heat-wall dependency tests also pass. Full suite not run;
  older unrelated scientific failures remain retained.
- All fifteen immediate provenance entries across the two reports match.

Main report SHA256:
`49e15678116ed4e248e3230db1a2b2decbda91a78b74846c58578cd9a89d39b1`.
Refinement report SHA256:
`02dd9423c42e22ef032103c0c6a224863eddce5445af3a323cc547d6d8686373`.

## Quantitative result and limits

Single filtered profile: source center(0,-.3), ell=.16, wall=.04.
Largest square side8, grid4096, spacing1/512:

```
N_direct = -201.776164877487
Mxx_direct = 3.53340297465021
Myy_direct = 4.53852123428214
normal moment algebra residual = 1.11445e-12
first-moment virial residual = 1.079027e-4
trace compatibility residual = 1.087361e-4
normalized zero-flux residual = 8.11428e-12
C anisotropy fraction = .308586338368
normalized flux curl = 1.21090563934
box4/8 spectral vector refinement = 2.548445e-4
box8 grid2048/4096 spectral vector refinement = 2.13731e-10
```

The former zero-flux failure is resolved in this separately finer sampled
calculation, not deleted or reclassified as an original pass. Finite-box
moment effects remain measurable. Anisotropy and curl show why one cannot
reuse the previous radial-potential metric construction.

Independent internal reviewer Heisenberg checked both the analytic
identities and main implementation read-only, with no blocking mismatch.
Important review qualifications retained:

1. FFT implements periodic D_L, not exactly full-plane D. Tiny normal
   residual checks primarily periodic Parseval/gradient consistency, not
   full-plane accuracy. The plane virial formula is not an exact periodic
   identity; image effects remain even with negligible edge profile.
2. The spectral refinement vector mixes N and M, numerically dominated by
   N. It cannot certify each component, flux or curl to that tolerance.
3. Initial unit tests checked formulas, not the full FFT pipeline. The
   separate post-review Gaussian pipeline test addresses that specific gap;
   it does not prove the full anisotropic solution or its continuum limit.

Reviewer did not execute tests or replays or separately audit the refinement
implementation. No external specialist validation or novelty claim. Reviewer
closed and all batch jobs exited at this checkpoint.

## Next action, not a reduced goal

Integrate these source-dependent stress moments over the actual compact
ket source and its reflection. Do not multiply a single profile by total
source mass. Exploit the exact separability

```
f_b(x,y)=h_ell(x-b_x)*q_b_y(y), q_b_y=chi_-(y)*h_ell(y-b_y)
|fhat_b(kx,ky)|^2=exp(-ell^2*kx^2)*|qhat_b_y(ky)|^2.
```

Thus A0,A1,C depend on b_y but not b_x. One-dimensional profile transforms
and a transverse Gaussian quadrature can replace a separate large 2D FFT
at every source point. Validate this implementation against the saved
profile check, refine momentum integration independently from source
integration, and retain any numerical interpolation error as a separate
quantity. Both caps and source weights must match the original source.

Then reconstruct the actual tensor constraint data and derive the quantum
boundary response with specified filter/slice/metric transport and contact
subtraction. Necessary constraints alone do not select the physical bulk
solution. The actual modular graviton/QES contribution, interacting state
map, missing matter contribution and unfitted complete entropy ledger are
still required; none is declared complete by this batch.
