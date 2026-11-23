"""Bounded static circle-scalar discrimination calculation, not a data fit."""

import hashlib
import json
import math
import os
from pathlib import Path
import platform
import shutil

ROOT = Path(__file__).resolve().parents[1]
GRID = (0.5, 1., 2., 4.)
TOL = 1e-12
EPS = .01
IMAGE_COUNT = 10000


def positive(value):
    if isinstance(value, bool) or not math.isfinite(value) or value <= 0:
        raise ValueError("Finite positive value required")
    return float(value)


def count(value, minimum=0):
    if isinstance(value, bool) or not isinstance(value, int) or value < minimum:
        raise ValueError("Invalid integer truncation")
    return value


def excess(x):
    x = positive(x)
    return 2 * math.exp(-x) / (-math.expm1(-x))


def response(x, profile="point"):
    positive(x)
    if profile not in ("point", "uniform"):
        raise ValueError("Unknown source profile")
    return 1 + excess(x) if profile == "point" else 1.


def tail(x, n):
    x, n = positive(x), count(n)
    return 2 * math.exp(-(n+1)*x) / (-math.expm1(-x))


def terms_needed(x, tolerance=TOL):
    x, tolerance = positive(x), positive(tolerance)
    estimate = math.ceil((math.log(2) - math.log(tolerance)
                          - math.log(-math.expm1(-x))) / x - 1)
    n = max(0, estimate)
    while tail(x, n) > tolerance:
        n += 1
    while n and tail(x, n-1) <= tolerance:
        n -= 1
    return n


def tower(x, n):
    x, n = positive(x), count(n)
    return 1 + 2 * math.fsum(math.exp(-k*x) for k in range(1, n+1))


def image_response(x, k=IMAGE_COUNT):
    x, k = positive(x), count(k, 1)
    result = 2/x + 4*x*math.fsum(1/(x*x + (2*math.pi*j)**2)
                               for j in range(1, k+1))
    return result, x/(math.pi**2*k)


def force_response(x):
    x = positive(x)
    q, denominator = math.exp(-x), -math.expm1(-x)
    return response(x) + 2*x*q/denominator**2


def force_tail(x, n):
    x, n = positive(x), count(n)
    q, denominator = math.exp(-x), -math.expm1(-x)
    return 2*math.exp(-(n+1)*x)*(1/denominator + x*((n+1)/denominator + q/denominator**2))


def match_single(d1, d2):
    d1, d2 = positive(d1), positive(d2)
    if d2 >= d1:
        raise ValueError("Decaying positive excess required")
    log_u = math.log(d2) - math.log(d1)
    return {"amplitude": math.exp(2*math.log(d1)-math.log(d2)),
            "lambda_over_r0": -1/log_u, "q_single": d2/d1,
            "third_excess": d2*(d2/d1)}


def log_discriminator(d1, d2, d3):
    return math.log(positive(d1)) + math.log(positive(d3)) - 2*math.log(positive(d2))


def interval_halfwidth(epsilon):
    if not math.isfinite(epsilon) or not 0 <= epsilon < 1:
        raise ValueError("Relative error must be in [0,1)")
    return 2*(math.log1p(epsilon)-math.log1p(-epsilon))


def comparison(x):
    ds = [excess(j*x) for j in (1, 2, 3)]
    rival = match_single(*ds[:2])
    q = math.exp(-x)
    t = log_discriminator(*ds)
    analytic_t = math.log1p(q/(1+q+q*q))
    fractional_gap = (ds[2]-rival["third_excess"])/ds[2]
    if abs(t-analytic_t) > TOL or abs(fractional_gap-q/(1+q)**2) > TOL:
        raise AssertionError("Independent discriminator algebra disagrees")
    return {"x0": x, "excesses": ds, "single_mode": rival,
            "radius_over_r0_from_first_two": [j/math.log1p(2/ds[j-1]) for j in (1, 2)],
            "held_out_gap": ds[2]-rival["third_excess"],
            "held_out_fraction_of_excess": fractional_gap,
            "held_out_fraction_of_total_response": (ds[2]-rival["third_excess"])/(1+ds[2]),
            "log_discriminator": t, "critical_relative_error": math.tanh(t/4),
            "excludes_single_for_fixed_1pct_intervals": t > interval_halfwidth(EPS),
            "guarantees_rejection_for_all_1pct_center_perturbations": t > 2*interval_halfwidth(EPS)}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def run():
    if shutil.disk_usage(ROOT).free < 100*1024**3 + 50*1024**2:
        raise RuntimeError("Disk reserve would be breached")
    for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
        if os.environ.get(key) != "1":
            raise RuntimeError(f"Set {key}=1 before starting")
    rows = []
    for x0 in GRID:
        n = terms_needed(x0)
        for j in (1, 2, 3):
            x = j*x0
            image_value, image_bound = image_response(x)
            mode_value = tower(x, n)
            for profile in ("point", "uniform"):
                f = response(x, profile)
                approximate = mode_value if profile == "point" else 1.
                bound = tail(x, n) if profile == "point" else 0.
                numerical_error = abs(f-approximate)
                if numerical_error > bound + 4e-15*max(1, f):
                    raise AssertionError("Mode-tail verification failed")
                if profile == "point" and not -1e-14 <= f-image_value <= image_bound+1e-14:
                    raise AssertionError("Image-tail verification failed")
                rows.append({"x0": x0, "j": j, "x": x, "profile": profile,
                             "response": f, "finite_tower_response": approximate,
                             "terms": n if profile == "point" else 0,
                             "mode_tail": bound, "numerical_difference": numerical_error,
                             "image_response": image_value if profile == "point" else None,
                             "image_tail_bound": image_bound if profile == "point" else None,
                             "force_response": force_response(x) if profile == "point" else 1.})
    files = ["docs/extra_dimension_contract_20260922.md", "docs/extra_dimension_next_steps_20260922.md",
             "scripts/extra_dimension_response.py", "tests/test_extra_dimension_response.py",
             "data/derived/extra-dimension-v1/sources.json"]
    report = {"classification": "KNOWN_CIRCLE_RESPONSE_RESTRICTED_DISCRIMINATION_NOT_DISCOVERY",
              "cases": len(rows), "grid": list(GRID), "mode_tolerance": TOL,
              "image_count": IMAGE_COUNT, "relative_error_on_excess": EPS,
              "error_interpretation": "deterministic synthetic intervals; not experimental precision",
              "log_interval_halfwidth": interval_halfwidth(EPS), "random_seed": None,
              "workers": 1, "thread_environment": {key: os.environ[key] for key in
                 ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS")},
              "python_version": platform.python_version(), "rows": rows,
              "comparisons": [comparison(x) for x in GRID],
              "hashes": {path: sha(ROOT/path) for path in files}}
    target = ROOT / "data/derived/extra-dimension-v1/result.json"
    payload = json.dumps(report, indent=2, allow_nan=False) + "\n"
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        if target.read_text() != payload:
            raise RuntimeError("Existing result differs; refusing overwrite")
    else:
        with target.open("x") as stream:
            stream.write(payload)
    print(json.dumps({"result": str(target), "sha256": sha(target),
                      "cases": len(rows), "comparisons": report["comparisons"]}, indent=2))


if __name__ == "__main__":
    run()
