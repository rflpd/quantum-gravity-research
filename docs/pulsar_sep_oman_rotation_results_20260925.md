# Held-out orbital rotation check failed

The frozen sine/cosine hypothesis used only the full-step oman evaluations
to predict the two existing half-step evaluations. No parameter step was
changed and no data or historical mismatch was fitted. Native radian scale
is0.025776207504822082. Inputs passed hash, finite-row and full non-residual
identity checks, including BATs.

| Held-out quantity | Relative whitened mismatch | Maximum absolute mismatch |
| --- | ---: | ---: |
| Odd response | 0.0113714% | 0.0504462ns |
| Even response | 1.6239720% | 0.0552086ns |
| Minus-half-step change | 0.0084843% | 0.0408833ns |
| Plus-half-step change | 0.0231271% | 0.0985552ns |

The frozen rule required BOTH odd and even mismatches <=1%. The even check
fails. Good total-response predictions do not override that failure because
the even response is small (whitened norm0.0680447 versus odd8.3785573).
The result supports approximate rotation behavior but rejects this particular
local qualification rule. It neither establishes an exact sinusoidal full
model nor isolates the cause of the remaining mismatch.

Discrepancies of tens of picoseconds overlap the scale at which earlier
noise experiments showed arithmetic effects; orbital integration and implicit
delay inversion are additional possibilities here. No new physical effect
follows and no numerical culprit has yet been proved for oman.

Artifacts: `data/derived/pulsar-sep-oman-rotation-v1/` stores frozen protocol,
full predicted/observed vectors and hashes. `scripts/pulsar_sep_oman_rotation.py`
refuses overwrite. Three targeted tests pass, covering exact synthetic
rotation, a quartic counterexample, zero-signal rejection, and saved failure
replay. The preceding full suite passed78 tests; not rerun for this addition.

## Next action

Do not relax the threshold or fit extra harmonic/polynomial terms. Instead
inspect and test rotational covariance of the actual initial-state mapping
and RHS. A shared baseline trajectory rotated about the line of sight may
permit a controlled observer-geometry derivative without re-integrating each
angle, but this requires explicit covariance checks and an unchanged-zero
control before use. Audit all enabled orientation-dependent terms first;
do not assume covariance for a different theory/parameter configuration.

This route tests a structural property of the equations, rather than adding
more finite-difference step searches. If covariance fails, preserve the
counterexample and do not apply the shared-trajectory shortcut. Original
full nuisance qualification and published-residual reproduction remain
failed. No projection, fitted constraint, discovery or running jobs.
