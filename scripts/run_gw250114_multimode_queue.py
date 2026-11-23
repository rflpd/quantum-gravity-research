#!/usr/bin/env python3
"""Finish the already-declared batch on four non-overlapping CPU groups."""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import signal
import subprocess
import time
import traceback

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT/"data/derived/gw250114-reference"
# These dependencies are already-running, bounded first-wave jobs. No retries.
QUEUE = [
    ("0,1,2,3", "multimode_20260915T050620611295Z_kerr_220_221_10M_seed2026091501_validation",
     [("kerr_220_221",10,2026091502),("kerr_220_221",8,2026091501)]),
    ("4,5,6,7", "multimode_20260915T050505256282Z_agnostic_two_10M_seed2026091501_validation",
     [("agnostic_two",8,2026091502),("kerr_220_221",8,2026091502)]),
    ("8,9,10,11", "multimode_20260915T050506423558Z_agnostic_two_10M_seed2026091502_validation",
     [("agnostic_two",12,2026091501),("kerr_220_221",12,2026091501)]),
    ("12,13,14,15", "multimode_20260915T050548886885Z_agnostic_two_8M_seed2026091501_validation",
     [("agnostic_two",12,2026091502),("kerr_220_221",12,2026091502)])]


def main():
    lock = BASE/"multimode_queue_v1.lock"
    descriptor = os.open(lock,os.O_CREAT|os.O_EXCL|os.O_WRONLY)
    os.close(descriptor)
    out = BASE/datetime.now(timezone.utc).strftime("multimode_queue_%Y%m%dT%H%M%S%fZ")
    out.mkdir(exist_ok=False)
    (out/Path(__file__).name).write_bytes(Path(__file__).read_bytes())

    def allocation(entry):
        cpus,dependency,jobs = entry
        label = cpus.replace(",","_")
        report = {"status":"WAITING_FOR_FIRST_WAVE","cpus":cpus,"dependency":dependency,"jobs":[]}

        def save():
            tmp = out/f"allocation_{label}.tmp"
            tmp.write_text(json.dumps(report,indent=2)+"\n")
            tmp.replace(out/f"allocation_{label}.json")

        save()
        try:
            first = json.loads((BASE/dependency/"summary.json").read_text())
            if first["cpu_affinity"] != [int(value) for value in cpus.split(",")]:
                raise ValueError("Dependency CPU allocation mismatch")
            deadline = time.monotonic()+1900
            while Path(f"/proc/{first['pid']}").exists():
                if time.monotonic()>deadline:
                    raise TimeoutError("First-wave process still present after bounded wait; no new job launched")
                time.sleep(1)
            report["dependency_terminal_status"] = json.loads((BASE/dependency/"summary.json").read_text())["status"]
            report["status"] = "RUNNING_QUEUE"
            save()
            for kind,start,seed in jobs:
                command = [str(ROOT/".tools/ringdown/bin/python"),str(ROOT/"scripts/sample_gw250114_multimode.py"),
                    "--model",kind,"--start",str(start),"--seed",str(seed),"--cpus",cpus,"--validation"]
                row = {"command":command,"status":"RUNNING","model":kind,"start_M":start,"seed":seed}
                report["jobs"].append(row)
                log = out/f"{kind}_{start}M_seed{seed}.log"
                row["log"] = str(log.relative_to(ROOT))
                began = time.monotonic()
                print(f"Starting {kind} {start}M seed {seed} on CPUs {cpus}",flush=True)
                with log.open("w") as stream:
                    process = subprocess.Popen(command,cwd=ROOT,stdout=stream,stderr=subprocess.STDOUT,start_new_session=True)
                    row["pid"] = process.pid
                    save()
                    try:
                        code = process.wait(timeout=1830)
                    except subprocess.TimeoutExpired:
                        os.killpg(process.pid,signal.SIGTERM)
                        try:
                            code = process.wait(timeout=15)
                        except subprocess.TimeoutExpired:
                            os.killpg(process.pid,signal.SIGKILL)
                            code = process.wait()
                        row["outer_timeout"] = True
                row.update(status="COMPLETED" if code == 0 else "FAILED",exit_code=code,wall_seconds=time.monotonic()-began)
                save()
                print(f"Finished {kind} {start}M seed {seed}: exit {code}",flush=True)
            report["status"] = "FINISHED_QUEUE"
            save()
        except BaseException as error:
            report.update(status="FAILED_QUEUE",error=str(error),traceback=traceback.format_exc())
            save()
            raise

    print(f"Queue: {out.relative_to(ROOT)}",flush=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        list(pool.map(allocation,QUEUE))
    print("All remaining declared fits reached terminal status",flush=True)


if __name__ == "__main__":
    main()
