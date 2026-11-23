# Finite extension as a vacuum Einstein residual

## Linear geometric classification

The two representatives of the
[finite-conversion ledger](holographic_bulk_nonuniform_finite_argument_20261013.md)
agree on fixed-induced-metric tests. Define Bstar by replacing K-2 in
the last term of Bfull with K-2-zeta^2 R[g0]/2. This is a candidate
linear conversion representative, not a selected physical action.

At the AdS background let E_ab=G_ab-g_ab and let E below denote its
first variation. The varied normal is included in normal projections.
The trace and linear Gauss identities give

```
delta R=-2 tr E,
delta(Rnn+2)=E_nn-tr E,
delta Rni=E_ni,
delta(K-2-zeta^2 R[g0]/2)=E_nn.
```

With L=log2+EulerGamma/2, the representative becomes

```
Bstar^(1) = [5E_nn+(9-6L)trE]/(96pi*zeta^3)
 -(L-11/6)*(n.partial trE)/(32pi*zeta^3)
 +(6L+7)*D_gamma^i E_ni/(384pi*zeta^3)
 +(2L-3)*Delta_g0 E_nn/(256pi*zeta).
```

These are linear identities around an umbilic AdS wall, not a nonlinear
factorization theorem. Bstar vanishes on linear vacuum Einstein solutions.
The difference between the representatives is
(2L-3)*zeta*Delta_g0 delta R[g0]/(512pi), which on the pure-AdS Weyl
graph equals -(2L-3)*zeta*p^4*omega/(256pi). Both consequently pass the
ordered asymptotic fixed-momentum primary test. That test cannot choose
their finite-wall extension.

## Sourced counterexample

For the established particular metric h=-C(Hess-g)F, Box F=3F,
E[h]=h/2 and trh=0. It follows that the trace terms vanish but

```
Bstar[h] = 5h_nn/(192pi*zeta^3)
 +(6L+7)*D_gamma^i h_ni/(768pi*zeta^3)
 +(2L-3)*Delta_g0 h_nn/(512pi*zeta)
```

need not. For the separated point-source F=z^3/(z^2+x^2+y^2)^3,
at x=y=0 we obtain E_nn=-4C/z^3, D_gamma E_ni=24C/z^3 and
Delta_g0 E_nn=144C/z^5. Their combined result is

```
Bstar = C*(36L-35)/(24pi*z^6),
```

which is nonzero. This tests the complete combination, not merely that
the sourced Einstein tensor is nonzero. z is positive throughout;
this is not a coincident boundary limit.

The same kernel convolved with both actual reflected preparation caps,
C=3/sqrt2, at x=.1,y=0 gives:

| z | Bstar on the smooth sourced metric |
| --- | ---: |
| .08 | -.00451820924463 |
| .16 | .000694459065502 |
| .32 | .000877388926241 |

Maximum source32x64 to48x96 relative change5.79222e-8. These are
local values of the linear conversion density. They are NOT an integrated
source-weighted functional, entropy coefficient, or proof of a nonzero
boundary limit. In particular these evaluation points lie in the
preparation gap, where the external local J vanishes. The convolution
demonstrates a nonzero operator response, not its integrated contribution.

## Equations of motion do not authorize deletion

Writing the linear differential functional above as D[E], the coupled
equation gives the exact bookkeeping distinction

```
D[E] = D[E-8pi G T] + 8pi G D[T].
```

Only the first term is proportional to the coupled metric equation.
Even for that term, a boundary field redefinition with normal derivatives
requires admissible boundary data and its induced boundary terms. No such
field redefinition has been constructed here. A consistent change can
move contributions into matter, source definitions and surface/entropy
terms; deleting only this gravitational representative is unjustified.
For general background on higher-order field-redefinition bookkeeping,
see [Criado and Perez-Victoria](https://arxiv.org/abs/1811.09413); only the
abstract was checked in this batch. Our boundary-specific conclusions
come from the identities above, not a claimed application of their theorem.

## Evidence and internal review

Six gates, fresh full replay including five hashes, and three focused
tests pass. The tests cover algebra, kernel homogeneity and the actual
source counterexample; they do not independently recompute general
nonlinear curvature or prove a full gravity/matter variational principle.
No failed production gate. All command sessions terminated.

Report: `data/derived/holographic-bulk-einstein-extension-v1/report.json`.
SHA256: `a0491b3fcbd190e4c37dcfbd5f6a89df20dff0e73e754ac73a69e549bae714c6`.

```
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_bulk_einstein_extension.py --verify
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p test_holographic_bulk_einstein_extension.py -v
```

Huygens (01a135ad-b0eb-7bd3-8758-81fd97359471) independently checked
the geometric rewriting, source reduction, and coupled-equation caveat.
Read-only analytic review, no numerical reruns; completed and closed.
Reviewer noted that extension ambiguity and graph invisibility were
already documented. The incremental result is the explicit residual
factorization and combined nonzero sourced counterexample, not resolving
that ambiguity. No external peer review or novelty is claimed.

## Next decisive task

Do not add more vacuum or source-point checks. Derive the finite-wall
conversion on variations with nonzero induced curvature from the same
regulated generating functional and canonical weak action, retaining
source/measure transport and both scalar and gravitational endpoints.
Use that calculation to fix the intrinsic curvature coefficient in the
declared scheme, or explicitly carry it as a scheme parameter with its
matter/source/surface conversion. An asymptotic zero target cannot do this.
No term may be dropped as vacuum-EOM-proportional in the sourced entropy.
The physical mixed inverse, selected modular QES term and complete entropy
remain unfinished; the full goal stays active.
