# Retained Refinement Reconstruction

One diagnostic degree30 reconstruction was run into a separate exclusive
directory, reusing the unchanged fixed-design refinement implementation.
All four solution vectors, all three correction vectors and all column
scales match the original arrays exactly. Scalar state diagnostics also
match exactly. Saved comparison replay (`--check-only`) passes.

This does not reproduce or explain the earlier failed exact-array replay.
Its in-memory arrays were not retained, so their differing elements are
unknown. The new matching run is not a replacement baseline or permission
to disregard the failure. Do not rerun until a desired pass count appears.

## Artifacts

- `scripts/sgb_refinement_replay_capture.py`: builds one retained diagnostic
  run and compares all arrays, with mismatch counts, locations and sizes.
- `data/derived/sgb-refinement-replay-capture-v1/degree-30/`: complete
  states.npz and report.json from the diagnostic run.
- `data/derived/sgb-refinement-replay-capture-v1/comparison.json`: exact
  comparison result, source/input/archive hashes and limitations.

```sh
env OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 scripts/sgb_refinement_replay_capture.py --check-only
```

This command compares the saved artifacts; it is not another numerical
reconstruction. Both the original baseline and diagnostic reconstruction
are retained unchanged. The original failed replay remains documented in
`sgb_fixed_design_refinement_20260926.md`.

## Next Evidence-Led Step

Use the degree26 refinement, whose first full replay passed, for a paired
physical-effect control: recover the fixed step3 parameters without
rounding the extended solver vector to binary64, verify recovery precision,
then run the same fresh residual probes against the unrefined degree26 fit.
Do not choose among iterates based on physical residual improvement.
Keep degree30 refinement unqualified while its earlier replay failure is
unexplained. This allows a test of whether solve correction matters
physically without pretending the failure was resolved.

No new physical parameters, qualified metric or new physics in this batch.
