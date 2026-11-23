# Finite spin model matching diagnostic

Date: 2026-10-01. Goal ACTIVE. Previous batch was progress: it established
the original moving-state map and evaluated the interaction coefficient.
This batch prioritizes the scientific discrepancy over further numerical
precision. No baseline action or earlier physical report was modified.

## Main outcome

The [source audit](holographic_finite_spin_resolution_audit_20261001.md)
finds an unproved identification, not an explicitly specified alternative
theory. The compared entropy paper excludes independent scalar quartics
but imports lowest-scalar VMFT data; the cited VMFT paper distinguishes
those vacuum-block data from the complete gravitational exchange. The
closest additional AdS3 inversion comparison has a spin-threshold caveat.
None of these sources, as inspected, settles the lowest light scalar.

The [contact derivation](holographic_contact_matching_argument_20261001.md)
now quantifies a possible physical modification. An added potential
`G lambda phi^4/4!` changes the connected lowest-scalar energy by

```text
delta K = lambda/[8pi(2D-1)].
```

This follows independently from a radial Fock-space matrix element and
a unit-normalized Witten contact followed by its Barnes pole projection.
At D=3/2, choosing lambda=-72pi changes K=-9/2 to the formal VMFT value
-9. This is explicitly a ONE-DATUM FIT in a MODIFIED THEORY, not an
explanation established by the sources and not an unfitted discovery.
The zero-quartic baseline remains unchanged.

## Hypotheses distinguished

| Proposed explanation | Result |
| --- | --- |
| One-body mass renormalization | Cancels in E2-2E1+E0; cannot repair this leading connected gap. |
| Missing overall factor two | Would double the independently fixed stress Ward term as well. |
| Drop every regular exchange term | Equivalent to lambda=-108pi at D=3/2; gives K=-45/4, not -9. |
| Add the matched finite scalar quartic | Matches K only, while changing the action; does not establish full VMFT equivalence. |
| Use crossing and Ward checks alone | Insufficient: a correctly normalized contact preserves both. |

There is one local contact diagram, not three. Its three crossing images
are the same function. Adding all three would preserve crossing while
overcounting the physical vertex by three; the independent matrix-element
check detects that mistake. Tests include this negative control.

A field redefinition alone is not an additional interaction. For example,
`phi=chi+G a chi^3` induces both `3G a chi^2 (partial chi)^2` and
`G a m^2 chi^4` in the matter Lagrangian bracket. Integration by parts and
the external free equation give
`chi^2(partial chi)^2 = -(m^2/3)chi^4` up to a boundary term. The two
on-shell contributions cancel. Standard normalizable falloff removes the
boundary term for these states; separated boundary insertions require the
corresponding consistent source prescription. Keeping only one induced
term would change the physics, not merely its variables.

The negative matched quartic is only a perturbative diagnostic. The
truncated potential does not supply a globally stable large-field theory.
No string completion, microscopic CFT or finite-G existence result follows.

## Second datum and next decisive test

Let the lowest scalar's squared OPE coefficient be
`C_OOX^2=2+G a1+O(G^2)` at fixed physical external D. A contact changes
both the dimension coefficient K and this amplitude. At v=1 the residual
Barnes function in the t convention is

```text
A(t)=M_contact Gamma(t/2)^4/Gamma(t).
```

Keeping the finite part as well as the logarithm of its double-pole
residue gives

```text
delta a1 = -2 A'(2D)-2 EulerGamma A(2D)
         = 2 delta K [EulerGamma+2 psi(D)-psi(2D)].
D=3/2: delta a1 = (5-8 log 2) delta K.
```

The following local invariant is therefore insensitive to an added
nonderivative quartic at this order:

```text
I = a1-(5-8 log 2) K.
```

This is a discriminator for that restricted class of model changes, not
a universal invariant under arbitrary derivative interactions. It gives
a stronger next question than tuning K repeatedly: compute the complete
minimal-EFT finite scalar OPE coefficient a1 and compare I.

The formal two-chirality VMFT convention has `a00=-96h^2=-54` in the
1/c expansion at h=3/4, hence `a1=(2/3)a00=-36`. The earlier
[normalization audit](holographic_scalar_log_argument_20261001.md) must
be retained: the printed unsquared-residue formula and its expansion
are not identical conventions. Here the target is explicitly the formal
two-chirality result, not an unexamined transcription of that display.
Its invariant would be `I_formal=9-72 log 2`.

For the single matched quartic to reproduce BOTH formal numbers, the
minimal EFT would need

```text
a1_minimal = -27/2-36 log 2.
```

The complete minimal-EFT finite coefficient has not been analytically
isolated in this batch. Neither this necessary condition nor old
finite-radius samples prove it holds or fails. It is the next concrete
calculation; no extra free parameter should be adjusted after it is known.

As a diagnostic of the contact finite-part formula itself, the predicted
delta a1 at lambda=-72pi is 2.453298500158. Direct inverse-contact values
of `F_contact(z,z)/z^3-2 delta K log z` were 3.075048686654,
2.687042131818, 2.545856558888, and 2.485918006136 at z=.01,.003,.001,.0003.
They approach the derived target but are not certified error bars or an
independent measurement of a1_minimal. The command is reproducible:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -c "import sys,math; sys.path.insert(0,'scripts'); import holographic_contact_matching as m; k=-4.5; print(k*(5-8*math.log(2))); [(print(z,m.contact(z,z,coupling=-72*math.pi)/z**3-2*k*math.log(z))) for z in (.01,.003,.001,.0003)]"
```

## Verification and source record

The [independent mathematical review](holographic_contact_matching_review_20261001.md)
derives the Fock factors, external normalization, Schwinger integral,
Barnes residue, entropy sign and contact limitations. The separate source
review does not rederive the parent gravitational baseline. These distinct
review scopes must not be collapsed into a claimed independent replication
of every previous calculation.

268 targeted tests pass: 191 holographic, 67 entropy and 10 citation.
The new report replays numerically. Contact crossing/chirality/contour
diagnostics agree to better than 1.73e-14 relative on the three tested
configurations; no certified floating-point error is claimed.

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/holographic_contact_matching.py --verify
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_holographic_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_entropy_*.py'
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -m unittest discover -s tests -p 'test_citation*.py'
python3 scripts/holographic_contact_sources.py
```

Report: `data/derived/holographic-contact-matching-v2/report.json`.
SHA-256: `a5afacdfd3716443a3ef9b44c489708caabcd20a3da26ebd828bb662acb2a45d`.
The report hashes the argument, implementation and unchanged baseline
binding report; its flags explicitly identify the coupling fit and reject
baseline changes or a physical VMFT completion.

The reviewer found that the initial direct Gamma quotient silently gave
zero at D=60, despite the nonzero answer being representable as a float.
The helper now uses log-Gamma and explicitly rejects out-of-range nonzero
constants. Tests compare D=60 with a 60-digit reference and require D=1000
to fail explicitly rather than return zero. This does not make the entire
inverse/Barnes pipeline suitable for arbitrary large D. The analytic
formula remains general; numerical target checks use the stated modest
dimensions. Original report v1 is retained, with SHA-256
`de4280259ff48c7ed88f8455bbb7cff0a159c1b1562e340618923f1027011576`.
The v2 report records the corrected implementation, not a changed action.

New primary archive: [Penedones, 1011.1485v1](https://arxiv.org/abs/1011.1485v1),
838437 PDF bytes, SHA-256
`4a9495050d5be3e7720b2f7abf958a1003e6fca2f3861e9b43bd4dd31e78fd9c`.
The receipt records URL, retrieval time, PDF/text hashes and empty extraction
stderr under `data/raw/holographic-contact-audit-v1`; extracted text is in
the matching derived directory. Eq. (25) was inspected in both the PDF text
and primary HTML. Existing 1404.5625 normalization text was reused.
Other additional sources in the source audit were inspected online; that
audit does not claim they were newly archived.

## Goal status

The precise model comparison is now sharper, and a second-datum test is
available without fitting another coupling. However, the bounded source
search did not establish this discrepancy as a current community-open
problem or find an explicit published resolution. That original goal
qualification remains partial. External technical review is appropriate;
no paper-error announcement or novelty claim is justified. No author was
contacted. The moving final-quadrature and rounding gaps also remain open,
but they do not obstruct these exact leading-coefficient comparisons.

Next priority is the complete minimal-EFT finite OPE coefficient and the
contact-insensitive comparison, followed by a revised technical packet.
Do not replace this scientific test with more parameter scans, a retuned
action, or a declaration that general relativity has been broken.
Both reviewers are closed and all batch command sessions are terminal.
