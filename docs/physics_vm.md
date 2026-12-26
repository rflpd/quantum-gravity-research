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

## Decision after E53 · 26 December 2026

Recommend a dedicated, on-demand replay guest. Keep the live research
checkout and coordination on the host. Separate Cyber and Poke guests
do not need access to physics files or a shared writable directory.
The host exposes VT-x and a writable /dev/kvm. At this check it had
46 GiB of available RAM and 337 GiB of free space. The QEMU system
executable and virsh were absent from PATH. This check neither locates
the other VMs nor establishes their reservations.

Use [E53](einstein_common_20261226.md) as an additional benchmark.
The order-200 host run took 110.55 seconds elapsed and 110.17 seconds
of user CPU time, consistent with one busy core. More virtual CPUs
alone are unlikely to accelerate that run. In a clean guest run

```sh
python -m unittest tests/test_einstein_common.py
time python scripts/einstein_common.py 200
```

Check the lower bounds against the report. Compare the verified
inequalities even if printed interval endpoints differ. Isolation
tests reproducibility of the software environment. Independent
mathematical challenge still requires a separate derivation or check.
No guest was created or host packages installed for this decision.

Host portability check passed. A 41 MiB archive of f90e39b plus
the two E53 scripts and new test file reproduced the order-200
bounds in 111.94 seconds. All 14 common, population and jet tests
passed in 13.36 seconds. Python ran with -S and PYTHONPATH set
only to the host bootstrap site-packages. A fresh installation
and guest interruption test are still outstanding.

## E56 checkpoint · 26 December 2026

The recommendation remains an on-demand local guest with 4 vCPUs,
8 GiB RAM and 40 GiB thin provisioned. The host currently reports
47 GiB available RAM, 337 GiB free storage and writable /dev/kvm.
The other projects have separate VMs per the user. Their location
and reservations remain unverified. Confirm shared capacity before
provisioning. No guest or host packages were installed.

For a short acceptance run export the tracked checkout and follow
the [E56 replay](einstein_oriented_20261226.md#replay) instructions.
Start with the independent verifier and the balance check. Compare
the exact signed lower bound, both failing controls and the
17 targeted tests. Record peak resident memory as well as CPU and
elapsed time. The balance check used 123.9 user CPU seconds in
124.4 seconds elapsed on the host. This suggests running independent
checks concurrently when the budget allows. A guest will not give
the team a separate weekly allowance or survive a host reboot.

## E60 checkpoint · 26 December 2026

Use the guest for repeatable checks when capacity is confirmed. Keep
the 4 vCPU starting size. The high-spin sums now parallelize well on
the host. For a first comparison run the 10 quick packet and strip
tests and the single-process probe in the [E60 report](einstein_packet_20261226.md).
For the full fit set both worker defaults to four through the replay
option. Record elapsed time, cumulative CPU seconds and peak memory
against the same private commit. The current 32 hardware threads
and roughly 47 GiB available RAM are a snapshot. Guest reservations,
including whether Cyber or Poke use this host, remain unverified.
No installation, allocation or cross-project access was performed.

## E81 benchmark · 26 December 2026

The [spin-two replay](einstein_two_20261226.md#replay) is the current
acceptance test. A 42 MiB clean export of the staged research tree
passed all 17 quick tests in 1.7 seconds and reproduced the standalone
E79 integer bound using the host Python with -S and only the bootstrap
site-packages on PYTHONPATH. The full E79/E81 and E80 checks in the
working checkout took 122.0 and 134.7 seconds elapsed, with 121.6 and
134.2 user CPU seconds. The two checks can run side by side. Compare
the reported bounds and residual signs from a fresh guest installation
before making this routine. Keep provisioning on hold until the host
and competing reservations are known. No guest was created.

## E91 clean replay

26 December 2026. An on-demand guest is useful to check a fresh OS
or isolate long computations. We can already rerun the quick checks
without a VM. A 43 MiB Git export passed on this host in a fresh
Python 3.14.4 environment with the two pinned dependencies. No Git
metadata, user site, archive or original environments were needed.
25 tests and two independent numerical replays took 7.34 seconds
elapsed, 7.20 seconds user CPU and 51,588 KiB peak RSS per GNU time.
This is a host baseline. Guest performance and stop control remain
untested. No guest was provisioned.

After checking the guard and starting the host watcher per AGENTS.md,
export an identified commit with git archive. In the extracted tree
with a fresh virtual environment and requirements-bootstrap.txt
installed, run the following under the host controller.

```sh
bash scripts/einstein_replay.sh
```

Expect 25 passing tests and both replays inside the frozen E91
tolerance. The script uses a temporary directory for the referee
logs. Capture stdout and stderr with the commit ID. The script
does not have account access or police the reserve. Keep that
responsibility with the host. Before provisioning, confirm host
reservations for other workloads. No access to other guests is needed.

## E107 host check · 26 December 2026

Keep the proposed physics guest on demand. The host has a writable
KVM device, 32 hardware threads, 47 GiB RAM available and 337 GiB
free on the project filesystem at this check. One visible QEMU
process specifies two virtual CPUs and 2048 MiB. This does not
identify either project's VM or measure all reservations.
Neither virsh nor qemu-system-x86_64 was on the session PATH.
No guest or software was installed. Check the existing host VM
manager and shared capacity before provisioning.

In addition to the quick E91 replay, use this Bash command from
the exported tree in the bootstrap environment. The host run took
27.5 seconds for 66 tests. The E107 numerical checks cover the
explicit direct change and sampled edge bounds. They cannot
establish the infinite argument or an effective cutoff.

```bash
OPENBLAS_NUM_THREADS=1 python -m unittest tests/test_einstein_{signed_gap,theta_tail,radius,joint,two_heights,horocycle,radial,scalar_reference,scalar_distance,census,graft,rank,two,window,cusp,local_wave}.py
```

## E117 host check · 26 December 2026

Recommend a dedicated on-demand guest for clean replays. Keep the
single writable checkout, quota control and private GitHub credentials
on the host. The KVM device is writable. This check found 47 GiB of
available RAM and 336 GiB free storage. Neither virsh nor the QEMU
system executable was on PATH. Cyber and Poke have their own VMs.
Their placement and reservations remain unknown. No guest was created.

Use the [E116–117 quick replay](einstein_cells_20261226.md#replay)
from a clean export as a current acceptance check. Require agreement on
the corrected defect, packet variation and all 60 signs. The host norm
job used about 659 MiB peak resident memory. Start with the proposed
4 vCPUs, 8 GiB RAM and 40 GiB thin disk after checking available
capacity. Test cancellation from the host before longer batches.

## E130 acceptance benchmark · 26 December 2026

Use the [E130 replay](einstein_occupation_spin_20261226.md#replay)
environment to run the last two commands. Compare the three positive
solutions and their failures on the extra equation. The host joint
checker used 31.24 seconds of user CPU in 31.43 seconds elapsed,
peak RSS 166812 KiB. The 26 tests took 15.73 seconds. These numbers
cover one workload. Keep the initial 4 vCPU, 8 GiB, 40 GiB growable
proposal for parallel checks. No VM created. The host still has
about 47 GiB available memory and 336 GiB of free storage. Confirm
where the other guests run and what capacity is reserved first.
