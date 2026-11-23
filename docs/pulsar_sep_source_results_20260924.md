# Publication-date clocks and source verification

## Outcome

All five endpoint-compatible clock links have exactly equal bracketed node
slices over MJD56492.305416889269051 through59480.159759980791637 in
publication-date commit c23e36919e811a782ad239fe37ecab4c522b7672 and the
previously pinned maintained snapshot. Nancay/Paris whole files differ;
the other three files were reused by exact Git blob identity. This establishes
equal interpolation inputs under the same policy, not original-author runtime
identity or independent correctness of their calibrations. Sentinel and paired
cancellation caveats from the preceding audit still apply.

Receipt: data/derived/pulsar-sep-clock-history-v1/checks.json.
New retained clock source bytes:801902. Tests replay the five comparisons,
check pinned hashes and exercise bracketing/duplicate rejection.

Tempo2 source acquisition completed:202016byte tree plus125727620byte archive.
Commit f9fd985de1bf923afe2f98fd9207a291abf4f5e2; root tree
4c8d0a7febab5e965e59ae2e8cfcfe2a6e768df5. All828 blobs verify after only
the precise ident expansion authorized by the verified .gitattributes is
reversed in memory.46files contain52expansions. No files extracted/executed.
Archive bytes are preserved unchanged; they are not byte-identical Git blobs.

The original acquisition verifier exited1 at BTJmodel.C because it assumed
archive bytes equal Git blob bytes. This was a verifier assumption failure,
not demonstrated source corruption. Git documents the transformation at
https://git-scm.com/docs/gitattributes#_ident . The replacement verifier only
accepts the expected blob's own hash in an expanded marker on declared paths,
then checks the entire reconstructed blob hash and size. It does not discard
arbitrary differences. Its first development run also rejected the API's
commit-valued sha field; the final version checks that field and independently
reconstructs the root tree hash from its immediate entries.

Original script/acquisition retained. Final offline receipt:
data/derived/pulsar-sep-tempo-source-v1/checks-ident-v1.json.
Verifier: scripts/pulsar_sep_tempo_verify.py. Preserve its pinned contents.
No new network acquisition was needed to diagnose or verify the archive.
Git documentation was a browser read, not a retained source download.

## Verification and next action

`.venv/bin/python -m unittest discover -s tests -p 'test_pulsar_sep_*.py'`
passed26tests in6.751s. Includes complete source archive replay and negative
tests for changed code, wrong identity markers and undeclared ident paths.
A pre-existing parsed-author-text invalid-escape SyntaxWarning is emitted;
the author's Python was not executed.

Acquisition60585terminal1; final verifierterminal0; tests97141terminal0.
No active jobs.119GiB available;100GiB reserve maintained.
Total retained source additions in these two batches126731538bytes.

Proceed to isolated minimal baseline build under the already frozen
pulsar_sep_build_scope_20260924.md. configure.ac inspected statically:
GSL/CFITSIO/FFTW/PGPLOT have optional detection paths; this alone does not
prove that the required Nutimo evaluator can link without them. Configure
defaults float128 off and warns of precision limitations; choose precision
from the original Nutimo/Tempo2 interface before compiling, not from speed.
Do not run monolithic installers, optimizers, fits or auto-update clocks.
No new gravity constraint or quantum-gravity discovery established.
