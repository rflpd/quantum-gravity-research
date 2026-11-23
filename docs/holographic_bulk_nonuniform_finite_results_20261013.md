# Nonuniform finite conversion: results and resumed checkpoint

The user resumed the goal after the October 13 pause. The preceding pause
turn saved a checkpoint; it was progress, not an unresolved live wait.
The full research goal remains ACTIVE. This result concerns local scalar
regulator conversion, not the completed gravitational entropy correction.

## Saved production evidence

Trace-free report: `data/derived/holographic-bulk-anisotropic-finite-v1/report.json`.
SHA256 `9cd6272dc4f3290afd20c2371d8ece8b757ee4347d627472e789e281841e59de`.
Four production gates pass. Seven immediate provenance hashes rechecked.
Prior completed work records a matching full replay; it was not repeated
in this resumed batch. Four focused tests pass again.

Trace-minus-uniform report: `data/derived/holographic-bulk-trace-finite-v1/report.json`.
SHA256 `7eed503d0dde2b89e7a68531debc5d12757eb90789c7ddd95f82d0cbb170c00f`.
Three production gates pass. Eight immediate provenance hashes rechecked.
A full fresh replay with system python3 matches. Three focused tests pass.

With L=log(2)+EulerGamma/2, the two independently predicted conversions are

    B_tracefree=(6L-5)*p^2/(128pi),
    B_trace=(1-2L)*p^2/(64pi).

Largest finest-cutoff errors divided by p^2 are respectively 1.06766e-8
and 1.41734e-7. The trace experiment subtracts its uniform response; it
does not provide a separate absolute full trace finite part. These are
refinement-tested quadratures, not certified quadrature error bounds.
The integrators discard quad's own error estimates. No fits were used.

## Review and supplementary checks

Popper's completed follow-up review, recovered when the agent was closed
at pause, found no blocking code/report issue and confirmed the corrected
geometric coefficients. It did not rerun production. Its coverage request
is now addressed in `tests/test_holographic_bulk_trace_cutoff_supplement.py`:
one test with 18 nonzero-cutoff subcases compares the stabilized kernel
against the explicit damped kinetic, E1 and inverse kernels. It passes.
Frozen production scripts, tests, protocols and reports remain unchanged.

Two geometric coefficient tests pass with system python3. Together with
the seven original focused tests, the new cutoff test and three new weak
boundary-domain tests, 13 focused tests pass in this resumed batch.
The project-wide suite was not rerun; historical failures remain recorded.

Do not add B_P directly to the old curvature representative B_U: B_U already
contains a tangential contribution. The reconciled expression and its
extension ambiguity are in `holographic_bulk_nonuniform_finite_argument_20261013.md`.
The fixed-induced-metric tests do not select a unique general action.

## Environment and retained failures

The first symbolic test attempt used .venv/bin/python and failed because
that environment lacks sympy. System python3 has SymPy1.12 and SciPy1.11.4.
The .venv trace replay was terminal with a numerical replay assertion:
rows[0].angular_error 6.4254157550180935e-15 versus 6.63358257213531e-15.
The system-python replay then matched fully. No tolerance, scientific
threshold or saved report was changed to accommodate the other environment.
This is not evidence of cross-environment bitwise reproducibility.

The new weak-domain tests initially used structural equality for equivalent
SymPy expressions. Their assertion and symbol assumptions were corrected
before all three passed; see the accompanying argument. No failed saved
production artifact was overwritten.

## Next physical gate

`holographic_bulk_weak_boundary_domain_20261013.md` derives and tests the
radial Green concomitant and distinguishes a single weak pairing from
exchanging operator arguments. Independent reviewer Aquinas confirmed
the identities and caveats. This is a boundary-domain diagnostic, not a
full EH+GHY/source/reference variation or physical metric selection.

Use identical source, reference, gauge and boundary conditions before
comparing the actual action variation. The existing finite-wall heat
source has globally compatible regulated initial data; it is not the
unsmoothed asymptotic source. The finite normal-jet terms need retaining
even when the induced metric is fixed. Derive the full action variation
and establish regularity without replacing it by the already solved PDE.
Physical state mapping, homogeneous selection, actual modular/QES terms,
and the complete unfitted same-order entropy ledger remain unfinished.
