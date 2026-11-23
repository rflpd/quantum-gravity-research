# Actual prior runtime comparison scope

Standing-goal continuation. Previous numerical reconstruction was progress, not
production replay. Create isolated `.venv-prior-runtime` overlay with read-only
fallback to existing .venv packages; install only pinned checksum-verified wheels
into the new environment. Never modify .venv. New dependency+metadata download
cap64MiB;100GiB free floor. No sdist builds, networked installer resolution or
sampler. This scope explicitly permits executing the installed standard Bilby
prior classes, superseding previous batch-only no-install/no-execution scopes.

Compare Bilby2.6.0 distance prior with the saved reconstruction at all11908sample
distances and10001fixed support points; mass priors against analytic normalization.
Prespecified relative density agreement tolerance1e-10 for reconstruction versus
runtime, not continuous-versus-tabulated priors. No calibration or population
likelihood readiness inferred. Retain source hashes and complete runtime inventory.
NumPy2.2.6 retains np.trapz; current main .venv stays unchanged. This is not the
authors' full production environment. Starting source accounting2,414,599,571.
