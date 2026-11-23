#!/usr/bin/env python3
"""Archive exact versus truncated quantum-channel controls, with explicit scope."""

from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path

for key in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
os.environ["MPLBACKEND"] = "Agg"
os.sched_setaffinity(0, {8, 9})

import matplotlib.pyplot as plt
import numpy as np
from quantum_channel_checks import (
    classical_mixture, density, direct_quantum_interaction, local_evolution, negativity)

ROOT = Path(__file__).resolve().parents[1]


def main():
    out = ROOT/"data/derived/physics-bridge-v3"/datetime.now(timezone.utc).strftime("witness_%Y%m%dT%H%M%S%fZ")
    out.mkdir(parents=True, exist_ok=False)
    rows = []
    for theta in (0., .01, .05, .1, .3, np.pi/8, np.pi/4):
        exact, independent, truncated = local_evolution(theta)
        rows.append({"dimensionless_phase":theta,
            "exact_local_negativity":negativity(density(exact)),
            "first_order_state_negativity":negativity(density(truncated)),
            "first_order_formula":theta**2/(1+2*theta**2),
            "exact_vs_tensor_product_max_error":float(np.max(np.abs(exact-independent))),
            "direct_quantum_interaction_negativity":negativity(density(direct_quantum_interaction(theta))),
            "direct_interaction_formula":abs(np.sin(2*theta))/2})
    mixture_negativity = negativity(classical_mixture())
    error = max(max(abs(r["first_order_state_negativity"]-r["first_order_formula"]),
                    abs(r["direct_quantum_interaction_negativity"]-r["direct_interaction_formula"]),
                    r["exact_local_negativity"],r["exact_vs_tensor_product_max_error"]) for r in rows)
    if error > 1e-12 or mixture_negativity > 1e-12:
        raise ValueError("Exact quantum-channel control failed")
    report = {"status":"COMPLETED_MATHEMATICAL_CONTROL","rows":rows,
        "max_identity_error":error,"mixture_negativity":mixture_negativity,
        "source_inspiration":["https://arxiv.org/html/2511.07348v1",
                              "https://arxiv.org/html/2511.02683v4"],
        "limitations":["Finite two-qubit calculations, no gravitational degrees of freedom or experimental data",
            "The first-order state produces an artifact at the same order as omitted terms; not a physical signal",
            "A classical scalar coefficient controlling a direct quantum interaction does not establish quantum gravitational mediation",
            "These controls do not settle relativistic field factorization or the Aziz-Howl calculation",
            "No detector injections, alternative gravity fit, or new fundamental prediction"]}
    theta = np.linspace(0., .4, 101)
    fig, ax = plt.subplots(figsize=(7, 4), layout="constrained")
    ax.plot(theta, np.zeros_like(theta), color="#167b6a", label="Exact local evolution")
    ax.plot(theta, theta**2/(1+2*theta**2), color="#b15d30", label="First-order state artifact")
    ax.set(xlabel="Dimensionless phase", ylabel="Two-qubit negativity",
           title="Mathematical control: truncation can mimic entanglement")
    ax.legend(frameon=False)
    fig.savefig(out/"truncation_control.png", dpi=160)
    plt.close(fig)
    for source in (Path(__file__), ROOT/"scripts/quantum_channel_checks.py"):
        (out/source.name).write_bytes(source.read_bytes())
    report["artifact_sha256"] = {p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in out.iterdir()}
    (out/"summary.json").write_text(json.dumps(report, indent=2, allow_nan=False)+"\n")
    print(json.dumps({"output":str(out),"max_identity_error":error,"mixture_negativity":mixture_negativity},indent=2))


if __name__ == "__main__":
    main()
