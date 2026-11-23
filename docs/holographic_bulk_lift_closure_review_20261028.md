# Independent adversarial lift-closure review — 2026-10-28

Review started 17:21:07 UTC; parent-assigned hard save 17:28 and physics stop 17:29.
Only this new document is owned; frozen inputs are read-only. No nested
agents. Initial direct weekly meter 91% at 17:21:12; private 45-second
watcher session 35634 confirmed live. Stop threshold <=35% or unknown.

## Incremental checkpoint, 17:22 UTC

Read the RL1--RL4 draft, the complete remaining-lifts review, the current
checkpoint tops, boundary-completion domain sections 1--4 and source
ledger, and fractional-multiplier argument. The inherited transposition
proof fixes density z^-1 and radial form
z^-1(<q,phi_z>-<q_z,phi>), with the original tensor Cauchy functional
including B_T q/z. The missing gamma step is uniform differentiated
fast-boundary control; graph membership alone is insufficient.

Candidate sufficient finite order: H_nu^7 for zero-velocity scalar data
controls all combinations of Euler-radial and ordinary T/x derivatives
of total order <=3 uniformly down to z=0 on a bounded radial slab.
A safe integer-power alternative is D((1+K_nu)^4)=H_nu^8. The proof
and exact graph-order threshold will be recorded below. Initial gamma
requires only finite coefficient norms, not a new scalar state.

The chiral lift must be localized outside the entire observation causal
past and its commutator retained. The full trace, including B z^5,
should use its already proved form-energy/L6 estimate; demanding all
scalar graph orders for this unpeeled trace would be unjustified.

This is an incremental checkpoint, not yet a final acceptance.


## 1. Finite spectral boundary lemma: accepted, with explicit loss

Put nu=sqrt(5), p=nu+1/2, D=z partial_z, and let F(k,rho) be the
unitary Fourier--Hankel transform of u0. For zero initial velocity,
u(T)=cos(T sqrt(K_nu))u0. The inherited Hankel convention has measure
drho and kernel sqrt(z rho) J_nu(z rho), not rho drho.

The elementary kernel bound proposed by the parent is valid for all
positive r. One can prove it without a large-argument asymptotic:
Poisson's integral writes sqrt(r)J_nu(r)=c_nu r^p times the integral of
cos(rt)(1-t^2)^(nu-1/2) on 0<t<1. Each Euler derivative contributes a
polynomial of degree at most j in rt. The integrable positive weight
therefore gives |D_r^j(sqrt(r)J_nu(r))| <= C_j r^p(1+r)^j.
The integral and its hypothesis nu>-1/2 are the primary formula
[NIST DLMF 10.9.4](https://dlmf.nist.gov/10.9.E4); the derivative bound
and subsequent graph estimates are deductions here.

For 0<z<=Z, spectral Cauchy--Schwarz in rho followed by Plancherel in x
proves, uniformly on |T|<=T*,

    ||D^j partial_T^l u(T,.,z)||_(H_x^m)
        <= C z^p ||u0||_(H_nu^S),
    S > nu+j+l+m+1.                                    (C1)

Indeed choose s=S-l-m. After assigning the frequency factors for the
ordinary T derivatives and the H_x^m norm to (1+k^2+rho^2)^((l+m)/2),
the remaining Cauchy--Schwarz integral is bounded by

    integral_0^infinity rho^(2nu+1)(1+rho)^(2j)
                         (1+rho^2)^(-s) drho.

It is finite exactly in the displayed strict sufficient range
s>nu+j+1; rho=0 is harmless. Cosine and its time derivatives cost at
most (k^2+rho^2)^(l/2). The estimate has no division by zero frequency.
First apply this to finite spectral truncations; C1 applied to their
differences gives uniform convergence in the displayed weighted slice
norm. On every z>=epsilon the differentiated limits agree with the
usual interior distributional derivatives. This proves actual boundary
bounds for the closed realization, not merely a formal Frobenius trace.

The parent's concrete choice S=8 is valid for j+l+m<=4, since
nu+5<8. It controls all derivatives of tau=z^(1/2)u needed for its
Hessian, one additional radial derivative, and H_x^1 control. Thus

    sup_T ||q_gamma(T,.,z)||_(H_x^1) <= C z^Delta ||u0||_(H_nu^8),
    sup_T ||partial_z q_gamma(T,.,z)||_(L2_x)
                            <= C z^(Delta-1)||u0||_(H_nu^8),
    Delta=1+sqrt(5).                                    (C2)

The same argument controls q_gamma,T with total derivative order three.
A sufficient lower integer graph index is S=7 if only q in H_x^1,
q_z and q_T in L2_x are requested: each then needs j+l+m<=3 and
nu+4<7. S=8 is a convenient conservative choice, including q_z in
H_x^1. No sharpness claim is made for these graph thresholds.

For u0=chi(z)z^p gamma(x), H_nu^8 is bounded by C_chi ||gamma||_(H_x^8).
The lower fast root is in the Friedrichs form domain, its L_nu image
vanishes in the collar, and all radial images of positive order are
smooth and supported in the upper transition. Induction in the actual
operator domain proves D(B_nu^4), using the fixed limit-point endpoint.
This is the accepted frozen review's domain argument, with finite order
four made explicit. Shrinking lower-boundary cutoffs do not provide a
core in all these graph norms and are not used for C1.

## 2. Gamma identification with the original tensor transposition

Take the original advanced tensor solution phi for an arbitrary smooth
compact interior test psi, with zero final data. The inherited compact
kernel theorem, as recorded in boundary-completion domain section 4,
gives phi=O(z^2 log^M z), phi_z=O(z log^M z), uniformly in the needed
finite tangential test seminorms, with bounded causal support.

Apply the exact original tensor Green identity to q_gamma on z>epsilon.
The local Hessian intertwining identity gives L q_gamma=0. Equation C2
makes the radial boundary form

    z^-1(<q_gamma,phi_z>-<q_gamma,z,phi>)

O(z^Delta log^M z) after x pairing, uniformly throughout the finite time
slab, including T=0. Consequently its time integral tends to zero.
Interior regularization and the uniform bounds justify the identity;
there is no characteristic front defect for this finite-graph scalar
solution. Upper and lateral boundary terms vanish against phi's causal
support. The lift's compact upper initial support also has finite
propagation in the inherited scalar realization.

The initial tensor functional is integrable: the worst connection term
has density z^-2 q0 phi = O(z^Delta log^M z); the q1 and phi_T terms
have at least one extra power. KEEP the original C_L(q0,q1;phi),
including its B_T q0/z connection, its fiber pairing and its signs.
The result is

    <q_gamma,psi> = C_L(q_gamma(0),q_gamma,T(0);phi).

This is precisely U_H of those tensor data under the original reflecting
transposition definition. Compact lower tensor-data cutoffs converge in
this tested Cauchy functional by the same integrable bounds; they need
not converge in the auxiliary scalar's high graph norm. This closes the
identification gap, conditional on the already frozen original adjoint
kernel theorem, without invoking uniqueness in the weak H^sigma value
space and without assigning scalar rows independently.

C2 also supplies a direct tail bound. In one boundary spatial dimension,
||q||_(L6_x) <= C ||q||_(H_x^1); hence on a finite radial/time region,

    integral |q_gamma|^6 z^-3 dT dx dz
        <= C ||u0||_(H_nu^8)^6 integral_0^Z z^(6Delta-3) dz < infinity.

The same linear estimate holds for differences. The inherited L6-to-tail
criterion therefore applies directly, independently of RL4.

The equality above is for the AUXILIARY lift's exact tensor initial
pair, not for the full actual gamma germ. Its mixed differences start
at Delta+1>4+eta and stay in both actual remainder rows. In particular
the lift's tensor velocity is computed by differentiating its Hessian,
not declared zero because the scalar velocity is zero. The contact Z is
not replaced by this lift: retain Z_nn=kappa phi0 and its corresponding
normal-derivative contact, together with every induced Ward/source row
of the same tensor subtraction. The integer U+c family already contains
c; an additional complete c peel would double count it.


## Essential deadline closeout — PARTIAL, no further review

The parent called the parent-assigned 17:29 UTC physics stop. No further mathematical
reading, derivation or checking is authorized in this batch. Sections
1--2 above were saved during work. The following records conclusions
already reached before the stop, not a newly completed proof audit.
The remaining substantive review was NOT saved by 17:28. This is a
missed hard-save deadline; do not count unsaved work as completed review.

Parent read receipt:

- The complete closure argument was read at SHA256
  `2bb3b37cfae65b809dffe2b4864398a16522f9b3b3ab3283bbb5fecdcd3185d8`.
- Lines 125--225 of its corrected revision were read at SHA256
  `2e4a39583a555d664872ae9e452aeb2d9bf9b727137d87d7ce958549a0a23b36`.
  This is a targeted read, NOT a complete reread at that hash.
- The corrected text explicitly identifies the sum with localized actual
  data equal to the actual data on the complete initial causal past,
  retaining upper-localization differences and commutators. That fixes
  the literal global-data overstatement in the first read version.

Findings reached but not developed into a final written audit:

1. The parent's spectral orders are consistent with the saved C1 proof.
   S=8 suffices for gamma. S=9/2 is strictly greater than nu+2 and hence
   suffices separately for the trace's one Euler derivative, one ordinary
   time derivative, or H_x^1 slice norm. These are separate requests,
   not a claim of simultaneous total derivative order three at S=9/2.
2. The normalized B contribution has power 9/2. Its proposed annular
   H_nu^(9/2) factor h^(1/2) has a strict positive summability margin;
   the trace remainder improves this to h^(1/2+eta). The full trace must
   retain B and its remainder. Finite interior regularity and the stated
   conormal/ordinary-x norms must accompany this estimate. Do not infer
   all graph orders for the full trace from the fast-root gamma argument.
3. The chiral argument must keep the exact tensor initial velocity,
   the upper commutator, and the original tensor Cauchy functional.
   A cutoff beyond the complete causal past permits finite propagation
   to exclude the commutator on the observation. Global H_x^1 control
   avoids needing a lateral cutoff. No new defect was identified during
   the read, but the final independent written chiral audit is unfinished.
4. RL1/RL2 use the same strict Pitt/intertwiner conditions as the frozen
   multiplier proof; the local Hessian value/velocity estimate RL4 has
   the expected loss of three scalar derivatives and finite-slab control
   of low frequencies. A complete separate written RL4 audit was not
   finished. The direct L6 route in saved section 2 avoids depending on
   RL4 for the gamma tail.
5. Assembly must use the same tensor decomposition and center-preserving
   RD9/RD10 topology, retaining the independent integer velocities,
   normal Ward root, contact Z, full trace and both remainder jets.
   Tail continuity is its scope; compact physical interaction, full cap
   membership in a stronger topology and entropy are not established.

Status: the saved sections close the gamma identification gap relative
 to the inherited original adjoint-kernel theorem. The complete new
parent draft does NOT receive unconditional final approval from this
bounded review. Chiral/full-trace/assembly final written auditing and
reconciliation remain partial. No counterexample to those claims was
established. A later authorized batch may finish the finite-order norm
ledger and final parent reconciliation; this batch ends here.

Verification actually performed: the six OLD remaining-lifts algebra
gates were executed in memory and all passed, without writing their
frozen report. The parent's nine NEW gates were reported by the parent;
they were not read or independently rerun here. No nested agents were
used and no existing mathematical input file was edited.

Operational receipt: direct checks observed 91% through 17:25:41 and
90% at 17:27:19. Own watcher 35634 was confirmed live and its output
inspected through the 17:25:10 reading. One direct interval, 17:23:23
 to 17:25:25, was approximately 122 seconds and exceeded the requested
two-minute maximum; live background samples do not cure that lapse.
The remaining review save missed 17:28; this closeout is documentary
only after the parent-assigned stop, not an extension of the research window.

Essential closeout saved UTC: 2026-10-28T17:30:06.638756+00:00

Own watcher session 35634 stopped by interrupt; exit 130 confirmed.
Its final buffered sample was 90% at 17:29:46 UTC, inspected only
during shutdown. No other watcher was touched. No further physics
reading or derivation followed the stop.

Documentary attribution correction: the 17:28 hard-save and 17:29
physics-stop deadlines were parent-assigned bounded-review deadlines,
not user requests. The user reiterated the 30% weekly allowance reserve.
The partial scope and missed-deadline record remain unchanged. No further
research accompanied this correction.
