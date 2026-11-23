# Cap-preserving wall moments: frozen protocol

Previous turn: PROGRESS, independently checked leading free ket-tangent
convergence and saved new spectral tests. This batch advances canonical
wall stress and necessary gravitational constraint compatibility for that
same cap regulator. It is not full quantum metric variation or entropy.

For real smooth rapidly decreasing profile f=chi_-(y)h_ell^(2)(u-b),
D=|partial|, c=sqrt(2*pi*zeta), k=c*f, kz=c*(f/(2*zeta)-D*f),
ki=c*partial_i*f. Use existing canonical minimal stress. Set
A0=int f^2, A1=int f*Df, Cij=int k_i*k_j/|k| |fhat|^2 d^2k/(2*pi)^2.
Check general moment formulas derived in the companion argument.

Freeze zeta=.04, ell=.16 and source center (0,-.3), in the allowed ket cap.
This is a profile control, not numerical integration over the actual J.
The analytic identities apply pointwise in source center and can be
integrated against the actual source; numerical source integration remains
separate. Use full-plane Fourier operator approximated on periodic squares
of side2,4,8 with grids512,1024,2048; also side4 grid512 for resolution.
Compute f derivatives analytically, Df and its derivatives spectrally.

Pre-production gates:
- Normal moment real-space vs spectral formula relative error <1e-6.
- Flux first-moment tensor vs spectral virial formula error <1e-3 on
  largest box, normalized by spectral tensor norm.
- Zero total flux, normalized by integral absolute flux, <1e-8.
- Gravitational trace compatibility relative error <1e-3, using direct
  real-space moments rather than substituting the spectral identity.
- Box4/8 spectral [N,Mxx,Myy] refinement <1e-3 in vector norm and box4
  resolution512/1024 refinement <1e-4.
- Anisotropic C tensor fraction |Cxx-Cyy|/trace(C) >1e-4, and normalized
  curl ell*||curl Tzi||_2/||Tzi||_2 >1e-3. These diagnose loss of the
  prior radial-gradient simplification; they are not a physical anomaly.

Save exclusive report and all immediate hashes, preserve any failed gate,
and run fresh strict replay. Add separate unit checks for filter derivative,
Gaussian unfiltered moment limit and gravitational zero-moment algebra.
No gate tuning after production. Full-plane existence and boundary-state
selection do not follow from these necessary moment conditions.
