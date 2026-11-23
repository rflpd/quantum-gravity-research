# Single-frequency integration: partial gate

Date: 2026-09-26. Previous trajectory batch was progress. This batch completed
19 of24 cases and found a near-horizon numerical limitation. No discovery.

## Calculation

Script `scripts/direct_wave_source_integral_gate.py` integrates the source
operator along the generic-energy spin .7 trajectory at omega=.5,l=m=2.
The implemented quantity is the raw modal curvature coefficient per unit
particle mass: integral dt exp[i*omega*t-i*m*phi] W_source[Rin]/W_radial,
with the selected source window. The observer angular factor and frequency
Gaussian are not included. Release is t=0, not the waveform peak. Angular
inputs use the previously verified real-frequency convention. This is not an
event signal or a full waveform.

The initial window is the degree-seven smoothstep over60M; the fixed late
rolloff runs fromrstar=-20 to-75. The integration endpoint varies independently
of that rolloff. The measure dt/dy comes from the regular trajectory. The exact
release endpoint has zero window and is handled as a zero integrand without
evaluating a roundoff-sensitive turning-point potential.

Grid plan: endpoints-10,-20,-30,-40;1025,2049,4097 samples;TEUK andGSN.
Simpson integration in y. Wronskian evaluated over each full radial grid but
the integral normalization uses its value near r=3, not unstable local W values.
Full and reduced source-operator forms are also compared.

## Results and failed checks

All completed arrays and their hashes are retained in
`data/derived/direct-wave-source-integral-gate-v1/`. Report has
`completed:false`. `termination.json` records the researcher-initiated stop.

- GSN endpoint-10: last sampling refinement1.14e-10 relative;
  full-grid W variation2.04e-13 at4097 samples.
- GSN endpoint-20: last refinement2.97e-10 relative;
  W variation5.57e-10 at4097 samples.
- GSN endpoint-30: last refinement2.77e-8 relative;
  W variation2.51e-6 at4097 samples. Does NOT pass a1e-8 conservation gate.
- TEUK W conservation degrades already at-20 (~4e-5); at-30 it fails
  catastrophically despite similar integrated numbers. Do not count that
  agreement as independent validation of the deeper interval.
- TEUK endpoint-40,1025 samples returned with W variation3.90e9.
- The next GSN endpoint-40 call remained CPU-active without returning.
  After approximately122 seconds TOTAL batch elapsed time, its process was
  terminated with SIGTERM; the observed exit code was143. This was an explicit
  resource stop, not an inference that an observation timeout meant completion.

At the reliable GSN endpoint-20,4097 samples, the complex integral is close to
0.19302894-0.74885174i. Extending from-10 to-20 changes it by about0.19%.
The attempted extension to-30 suggests an additional relative change near3e-5,
but the deeper conservation failure prevents treating this as a certified tail
error. No convergence claim for the complete source integral or-75 endpoint.
Full/reduced operator agreement does not cure radial-solver errors.

Two new source-window tests pass (support/plateau and explicit degree-seven
polynomial convention). They do not validate the numerical radial solution.

## Decision

Do not start a spectrum. Next isolate whether the near-horizon failure lies
in the outgoing solution used for W, the ingoing solution needed by the source,
or both. Compare independently evaluated In solutions near the horizon while
determining W only in a validated overlap region. A stable local In asymptotic
or MST representation may avoid evolving the problematic outgoing component
deep inward, but this must be checked before use. Each future native-solver
case must run in a subprocess with a wall-time limit so a stalled case cannot
hold the batch indefinitely. Retain all numerical failures.

All sessions terminal. The research objective remains incomplete. This is a
GR numerical-control result, not a quantum-gravity finding.
