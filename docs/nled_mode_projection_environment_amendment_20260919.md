# Pre-calculation environment repair

The first parallel launch failed before any Hessian was calculated or any
science ledger was emitted: `threadpoolctl` is not installed. It had been
imported inside the worker, so the original nine preflight tests did not
exercise that dependency. Failure receipt:
`data/verification/discovery_nled_mode_projection_run_20260919.log`, SHA256
`d1edc6450f158bd95fafb17b0e308a8fa126cabc93092919eb4db2a402accbf7`.

No installation was performed. The repair follows `nled_jet_response.py`:
set OPENBLAS_NUM_THREADS, OMP_NUM_THREADS and MKL_NUM_THREADS to one before
spawning workers; record actual `/proc/self/task` thread count per worker.
Remove the worker's threadpoolctl import/context/info call. The numerical
formulas, cases, precision, signatures, angular orders and tolerances are
unchanged. The new tenth test calls the worker directly and checks its
result and resource receipt. All existing frozen action/jet files are intact.

Version hashes before/after the repair:

| File | Before | After |
| --- | --- | --- |
| scripts/nled_mode_projection.py | 1a6afa6452bbbcf2ec97f0c468156da6dea49f95cb9340e973400018ebb552d0 | 35a0ad93280e8986a8705a7da1f21a5a1aef03b8defbbd6e257099fcf9cd15ff |
| tests/test_nled_mode_projection.py | 4ee8a693308eeb69f90d454fdf423bca6e8d7c7cbfc3ed096e9b15b0efeca26e | c8f508ad2b527996a2acc78024a76d191f33b5f7236e4e7320367a47fd8f00e6 |

The initial config SHA256 was
`add8219835b87ae60c9e027b9a9b01c49a9ed6b55aa6abf5908724d48bd11ce4`.
Only the two repaired dependency hashes are amended in that config. The
unchanged contract SHA256 is
`7170d5b5887f426d7f200b974c791321b50bf850d9fd104cfdcd3cd6b105d380`.
The amended launch uses a different log, retaining the failure log.

The original nine tests passed in 16.794 seconds before this repair; that
was insufficient worker-path coverage, not a successful science batch.
