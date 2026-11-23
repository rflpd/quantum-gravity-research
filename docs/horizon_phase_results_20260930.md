# Horizon Phase Results and Interpretation

September 30, 2026. The frozen [protocol](horizon_phase_protocol_20260930.md)
is complete. These are fixed-background free-field controls using an imported
string reflection phase, not a reconstructed string state or a discovery.
Thermal occupation numbers alone do not certify a regular horizon. Conversely,
a phase-dependent difference from one vacuum kernel does not prove a physical
singularity: even an ordinary relative time shift produces that difference
unless the observable and coordinate identification are transformed together.

## Model and Reference Freedom

For a free massless chiral field in the declared Rindler frame, set
q=omega/a and s=log(-V1/V2), with V1<0<V2. The diagnostics are

```text
B[theta] = integral dq sin(theta/2)^2 / sinh(pi*q)^2
A[theta,s] = integral dq q [cos(theta+q*s)-cos(q*s)] / sinh(pi*q)
delta G = A/(4*pi*V1*V2).
```

At V1=-epsilon*exp(s/2), V2=epsilon*exp(-s/2), a nonzero A gives
deltaG=-A/(4*pi*epsilon^2). This fails smooth vacuum subtraction on the
SAME background, gluing and operator map. It is not a theorem excluding
other backgrounds or string-theoretic observable maps.

The analytic vacuum identity and time-shift control are

```text
integral dq q cos(q*s)/sinh(pi*q) = 1/[4*cosh(s/2)^2]
G0(V1,V2) = -1/[4*pi*(V1-V2)^2]
theta(q)=alpha*q:
Gtheta(V1,V2) = exp(alpha)*G0(exp(alpha)*V1,V2).
```

The derivative-field Jacobian exp(alpha) is essential. Fifteen controls
give maximum pullback error 5.20418e-18, while ignoring the changed map
produces a false-positive difference as large as 0.00801579. Section 5.1
of [Ben-Israel et al.](https://arxiv.org/abs/1512.01554v1) also permits
more general geometric changes; do not promote this test into a claim
that every nonlinear phase implies a physical singularity. The relative
time interpretation is also discussed by
[Papadodimas and Raju](https://arxiv.org/abs/1502.06692v1).

For the supersymmetric cigar in the first source, alpha'=2, E=p and
a=1/sqrt(2*k) imply the conditional phase identification

```text
theta_raw(q;k) = 2 Im logGamma(1+i*q/k)
theta_res(q;k) = theta_raw + 2*EulerGamma*q/k.
```

We chose the low-frequency linear subtraction before execution. It is not
a minimization over geometries. Importing the exact reflection factor does
not establish its identification with an entanglement phase in a complete
string state. The bosonic model in Stringy ER=EPR uses k-2, not this k.

## Executed Results

Twenty-five kernel cases cover k=5,10,20,40 and a compact-band control,
each at s=-2,-0.4,0,0.8,2 and frequency cutoffs 16/24. All frozen checks
pass. Eighteen finite-oscillator fixtures verify the occupation formula;
the cutoff-24 maximum error is 1.38778e-17. All seven focused unit tests
pass. A separate 60-digit calculation independently evaluates five of the
25 cases, with maximum relative discrepancy 1.08754e-14. It shares the
physical assumptions and is an arithmetic audit, not independent physics.

| Phase | s | A | B |
| --- | --- | --- | --- |
| string, k=5 | 0 | -1.703933615157677e-5 | 7.370610119824376e-8 |
| string, k=5 | 0.8 | -7.669147881054741e-4 | 7.370610119824376e-8 |
| string, k=20 | 0 | -5.232676418290981e-9 | 1.894351512518793e-11 |
| string, k=20 | 0.8 | -1.270675218386340e-5 | 1.894351512518793e-11 |
| compact band | 0 | -3.546058001540883e-3 | 2.516097127331753e-4 |

The compact-band phase is 0.4*exp(1-1/(1-x^2)), x=2(q-1), for |x|<1
and zero otherwise. It is exactly UV-trivial yet has nonzero B and A(0).
UV triviality alone is therefore insufficient for the fixed-background
criterion. This does not exclude a different geometric continuation.

The complex phase closure R(q+h)R(q-h)/R(q)^2, h=0.1, is unchanged by
an affine reference phase to within 6.418e-16 in 16 fixtures. It detects
nonlinearity, but not arbitrary frequency-dependent basis changes. Zero
closure is NOT sufficient regularity: it is blind to constant phases too.

## Large Level Limit

Our algebra, with no novelty established, gives

```text
theta_res = 2*zeta(3)*q^3/(3*k^3) + O((q/k)^5)
integral dq q^6/sinh(pi*q)^2 = 1/(42*pi)
integral dq q^7/sinh(pi*q) = 17/16
B_k ~ zeta(3)^2/(378*pi*k^6)
A_k(0) ~ -17*zeta(3)^2/(72*k^6).
```

At k=40, k^6 B=0.00121566907446912 and
k^6 A(0)=-0.339567172808369. Relative errors from the limits are
0.000904535 and 0.004688046, respectively, meeting the predeclared 1%
gate. These dimensionless diagnostics are not fractional GR deviations.
The independent moment checks agree to better than 1e-60.

Without extrapolating the small-q expansion into the UV, positivity gives

```text
B_tail(Q) <= 2/[pi*expm1(2*pi*Q)]
|A_tail(Q)| <= 4*exp(-pi*Q)*(Q/pi+1/pi^2)/(1-exp(-2*pi*Q)).
```

Dividing the bound at Q=k by the computed B gives at most 1.962e-7,
2.738e-19, 8.941e-45 and 1.519e-97 for k=5,10,20,40. In our chosen
reference, the finite B coefficient is dominated by q<k. That does not
remove the separate divergent inertial-momentum integral in the source's
fixed-free-field energy formula. With a finite upper momentum P,
that formula gives H_P=P*B/pi. Taking k large at fixed P and taking P
infinite at fixed k are different limits; neither is a backreaction result.

## Reproduction and Provenance

Run from /home/rfl/jwst with system python3, NumPy 1.26.4:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/horizon_phase_control.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_horizon_phase_control.py -v
```

Both commands were rerun successfully on September 30. A replay with
.venv/bin/python (NumPy 2.5.3) failed exact report equality due to the version
field and oscillator/closure roundoff. Its kernel and linear-control records
were identical, all scientific gates and seven unit tests passed, and its
maximum occupation difference was 6.939e-17. The original report was not
overwritten and exact verification was not weakened.

The independent audit script refuses to overwrite its receipt. Its
calculate() function can be called for a non-writing recheck. The primary
script similarly preserves reports by default. Source receipts retain
retrieval dates, versioned URLs, sizes and SHA-256 hashes.

| Artifact | SHA-256 |
| --- | --- |
| scripts/horizon_phase_control.py | 55215274926a305c74b13ec0c22401ebdc6792979da1183ed64af291a0e98ea4 |
| scripts/audit_horizon_phase_control.py | 771294d1193e65a9ab4fe51846c457be48d9dcb353cbe1a99c855e87629b736b |
| docs/horizon_phase_protocol_20260930.md | 2aeef9c913110185d9183e5e0b4c3e9a43b29e1f953dccc96f5912dbe878703f |
| data/derived/horizon-phase-v1/report.json | 03170454afa6055be78de816d0d53517fdfffbda230e27cf557e15dac8ae2ea5 |
| data/derived/horizon-phase-v1/audit_20260930.json | 1098f5c70620c0ef1f820f0fe8b5e7f18a462a4a5e5a065e1d0fde13144decd3 |
| data/raw/horizon-phase-v1/1512.01554v1.pdf | 009173611b800cb3d8cf3a2e26acff7ee24641d80b455c15b93fbed3061f2fb2 |
| data/raw/horizon-phase-v1/1502.06692v1.pdf | bc4485aa7671868c262141a214a6d3dc6e5e7dea7f41570b5271fb277bd8f5e6 |
| data/raw/horizon-phase-v1/2104.07233v3.pdf | 626d8199d697229af37dd00ee027b8bd3c6b63edaa4b02b9cd093435d84a1e81 |

New PDFs total 4,821,586 bytes, below the frozen 10 MiB limit. Text extraction
of 2104.07233v3 emitted an xref-reconstruction warning but exited zero;
relevant passages are readable and have been checked against the arXiv HTML.
Do not use extracted equation layout without checking the typeset source.

## Decision

Stop refining these phase kernels. They cannot establish the physical
string-state operator map. The next route is the worldsheet construction of
[Jafferis and Schneider](https://arxiv.org/abs/2104.07233v3), not an assumption
of Everett branches. The completed BTZ image sum is its equation 3.34 with
our exponent d=2j; reproducing that sum again adds no new evidence.

Before an amplitude comparison, retain the bosonic k-2 conventions, actual
state preparation, operator continuation and string-moduli contour. The
paper's equations 4.2-4.5 and 4.32-4.34 require particular care: screening
expansion coefficients occur at special momenta, not arbitrary physical
scattering states. Test reconstruction uniqueness before treating matching
pole data as a complete prediction. Full dynamics, novelty and empirical
relevance remain open. The approved goal remains active.
