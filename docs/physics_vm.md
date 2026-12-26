# Proposed local physics VM

Use a separate Linux KVM guest for independent replay and bounded solver
jobs. Keep the controlling Codex session, quota guard and private GitHub
access on the host. No VM has been provisioned. Check the other guests'
actual reservations before allocating resources.

Start with 4 vCPUs, 8 GiB RAM and a 40 GiB thin disk. This is an initial
allocation for the current calculations. Measure peak memory and elapsed
time on the same replay before increasing it. Leave the astronomy archive
on the host. Keep only one authoritative writable research checkout.
Transfer a clean snapshot of an identified private commit to the guest.
Record its commit ID, runtime versions and output hashes with each run.
Return logs and derived files for review. Avoid copying account credentials,
home directories and old virtual environments to the guest.

On 26 December the host had 16 physical cores, 32 hardware threads, 60 GiB
RAM and 337 GiB available disk. A clean working tree export including E50
was 41 MiB against 44 GiB in the local checkout. The 22 targeted tests and
two large angular solves can be replayed with the tracked data alone.
The export test used the host interpreter and dependency directory with
Python site initialization disabled. Guest performance and dependencies
remain untested. The 10% weekly allowance reserve applies across hosts.

## Acceptance test

From the controlling checkout run the guard and watcher as directed in
AGENTS.md. Stop the guest job if the guard stops authorizing work.
Count all guest solves towards the same 1800 cumulative solver seconds.
Use a fresh environment in the exported tree. The host test used Python
3.14.4 and python-flint 0.9.0.

```sh
python3.14 -m venv .venv-replay
. .venv-replay/bin/activate
python -m pip install -r requirements-bootstrap.txt
export OPENBLAS_NUM_THREADS=1
python -m unittest tests/test_einstein_{seed,anchor,wide,repair}.py
python scripts/einstein_seed.py --angular
```

Use Bash for brace expansion. Check the two signs and upper bounds
against [E50](einstein_seed_20261226.md). Before migrating routine work,
also regenerate and compare the saved coefficients and verify interruption
from the host. A local guest shares host power, storage and CPU, so a host
reboot still interrupts it.
