# NS5 Tensor Interaction Qualification

September 30, 2026. The preceding goal turn made progress by deriving and
testing the conditional phase-only entanglement constraint. This batch
qualifies the leading interaction of that physical tensor, without replacing
it by a scalar coset coefficient or claiming a full string four-point answer.

## Source Scope

Retain Maharana and Schwarz hep-th/9207016v1 from the previous batch for
the two-derivative NS-NS action. Archive Narayan and Rangamani
hep-th/0107111v2, whose thermal background and two-point/reflection results
are relevant but not a connected four-tensor amplitude. Archive Chang et al.
1407.7511v1, reading sections 2.1 and 3: its four massless DSLST states on
the Coulomb-branch spatial cigar are not our thermal continuum tensor.
Each new PDF must be below 5 MiB. A bounded source search does not establish
that no suitable amplitude exists in the literature.

Shenker and Stanford 1412.6087 was inspected online as a potential separate
holographic scattering route; do not import its shock-wave formula into the
NS5 background. No numerical result from that source is authorized here.

## Frozen Derivations

1. Demonstrate an orientation-preserving pi/2 rotation of two identical
   flat brane directions mapping the tensor generator T=diag(1,-1) to -T.
   At zero brane momentum in a rotation-invariant background/state, odd
   same-polarization amplitudes vanish. Show that invariant even operators
   and mixed tensor/metric vertices are not forbidden. This selection rule
   is not a statement about arbitrary polarizations, momenta or coherent
   symmetry-breaking states.
2. Starting with sqrt(-G) exp(-2Phi)[R+4(dPhi)^2-H^2/12], compute the Ricci
   scalar from the ten-dimensional diagonal metric with base (-A(r),1),
   five flat directions exp(2lambda)*(exp(q),exp(-q),1,1,1), and a unit S3
   multiplied by L^2 exp(2sigma). All three fields depend on t,r. Compare
   to a separately written warped-product reduction. Use H=2L^2 vol(S3)
   and L^2=k alpha'. Check its norm explicitly.
3. Define phi=Phi-3sigma/2-5lambda/2 and integrate the Laplacian terms by
   parts, retaining their weighted boundary terms. Derive the reduced
   action and check whether sigma=lambda=0 can be consistently fixed while
   retaining q and the two-dimensional metric/dilaton response. Check the
   sphere potential's first and second derivatives. These are classical
   two-derivative checks, not exact string-spectrum or thermal-stability
   claims. Spectator singlets/flux and omitted nonsinglet assumptions must
   remain explicit.
4. Verify that g=L^2 diag(-tanh(r)^2,1), phi=phi0-log(cosh r), q=0 solves
   the reduced metric and dilaton equations. Derive the cubic h*q*q and
   delta_phi*q*q source by direct first variation. Verify the off-shell
   diffeomorphism identity
   div(T)_b-J_phi*partial_b(phi)=E_q*partial_b(q).
   Include an on-shell flat-base, linear-dilaton countercheck showing why
   dropping J_phi fails. Do not integrate out a gauge-constrained metric
   with an invented scalar propagator.

Use exact SymPy identities, not fitted coefficients. One single-threaded
symbolic calculation and focused tests suffice; no parameter scan. Store
exclusive-create report, source hashes, script/protocol hashes and exact
replay. If any identity fails, preserve that result before correcting code
or assumptions. The output qualifies action and source structure only.

## Decision Rule

If the reduction passes, the next computation must solve the coupled
metric/dilaton constraints with specified boundaries and Green-function
prescription, then construct a connected response. A q-only cubic fit is
rejected if the symmetry forbids it. Absence of direct q^3/q^4 terms on the
fixed background is not absence of gravitational interactions: exchange
through the coupled fields can generate a four-point term. Do not claim
an entanglement prediction until the connected kernel and quantum state
are specified. Classical supergravity control requires large k, small tip
coupling and suitably bounded local energies, not merely E>1.
