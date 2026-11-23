#!/usr/bin/env python3
"""Read-only allowance checks during long derivations; caller must act on stop."""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--duration',type=int,default=1200)
args=parser.parse_args()
if not 1<=args.duration<=3600:
    parser.error('duration must be between1 and3600 seconds')
deadline=time.monotonic()+args.duration
while time.monotonic()<deadline:
    try:
        result=subprocess.run([sys.executable,str(ROOT/'scripts/research_quota_guard.py')],
                              capture_output=True,text=True,timeout=35,cwd=ROOT)
        report=json.loads(result.stdout)
        print(json.dumps({key:report.get(key) for key in
              ('checked_at_utc','decision','minimum_weekly_remaining_percent')}),flush=True)
        if result.returncode or report.get('decision')!='continue':
            raise SystemExit(result.returncode or 2)
    except (subprocess.TimeoutExpired,ValueError,OSError):
        print(json.dumps({'decision':'unknown','instruction':'Stop research; verify the live meter.'}),flush=True)
        raise SystemExit(2)
    time.sleep(min(45,max(0,deadline-time.monotonic())))
print(json.dumps({'monitor':'finished','instruction':'Check again before more research.'}),flush=True)
