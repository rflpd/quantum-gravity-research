#!/usr/bin/env python3
"""Verify pinned model functions and overlapping processed samples across starts."""

import ast
from datetime import datetime, timezone
import json
from pathlib import Path

import numpy as np

from gw_ringdown_inputs import sha256

ROOT = Path(__file__).resolve().parents[1]


def function_node(path,name):
    functions = [node for node in ast.walk(ast.parse(path.read_text())) if isinstance(node,ast.FunctionDef) and node.name == name]
    if len(functions) != 1:
        raise ValueError("Function selection must be unique")
    return functions[0]


def main():
    pinned = ROOT/"data/raw/physics-bridge-references/ringdown-source-dee4418"
    installed = ROOT/".tools/ringdown/lib/python3.12/site-packages/ringdown"
    source = json.loads((pinned/"source_manifest.json").read_text())
    for row in source["products"]:
        if sha256(ROOT/row["path"]) != row["sha256"]:
            raise ValueError("Pinned source integrity mismatch")
    functions = []
    for file,name in (("model.py","make_model"),("model.py","rd_design_matrix"),
                      ("model.py","chi_factors"),("qnms.py","coefficients")):
        original,current = function_node(pinned/"ringdown"/file,name),function_node(installed/file,name)
        identical = ast.dump(original)==ast.dump(current)
        reviewed_logging = False
        if name == "rd_design_matrix" and not identical:
            expected = ast.parse('if aligned:\n    logger.warning("aligned model is not reviewed for LVK use")\nif single_polarization:\n    logger.warning("single_polarization model is not reviewed for LVK use")\n').body
            if [ast.dump(node) for node in current.body[1:3]] == [ast.dump(node) for node in expected]:
                del current.body[1:3]
                reviewed_logging = ast.dump(original)==ast.dump(current)
        functions.append({"file":file,"function":name,"ast_identical":identical,
            "only_two_reviewed_unused_branch_warnings_differ":reviewed_logging,
            "calculation_ast_matches":identical or reviewed_logging,
            "pinned_file_sha256":sha256(pinned/"ringdown"/file),"installed_file_sha256":sha256(installed/file)})
    manifest_path = ROOT/"data/index/gw250114_multimode_inputs_v1.json"
    manifest = json.loads(manifest_path.read_text())
    data = {}
    for row in manifest["products"]:
        path = ROOT/row["path"]
        if sha256(path) != row["sha256"]:
            raise ValueError("Input hash mismatch")
        with np.load(path,allow_pickle=False) as arrays:
            data[row["start_M"]] = {key:arrays[key].copy() for key in ("strain","time","epoch","acf","fp","fc")}
    comparisons = []
    for start in (8,12):
        for detector in range(2):
            baseline,current = data[10],data[start]
            a = baseline["time"][detector]+baseline["epoch"][detector]
            b = current["time"][detector]+current["epoch"][detector]
            if len(np.unique(a)) != len(a) or len(np.unique(b)) != len(b):
                raise ValueError("Duplicate sample epochs")
            common,left,right = np.intersect1d(a,b,assume_unique=True,return_indices=True)
            delta = current["strain"][detector,right]-baseline["strain"][detector,left]
            start_delta = b[0]-a[0]
            phase = start_delta-np.rint(start_delta*4096)/4096
            comparisons.append({"start_M":start,"detector":["H1","L1"][detector],"overlapping_samples":len(common),
                "overlap_strain_bit_identical":bool(np.array_equal(current["strain"][detector,right],baseline["strain"][detector,left])) if len(common) else None,
                "max_abs_overlap_strain_delta":float(np.max(np.abs(delta))) if len(delta) else None,
                "start_offset_native_16kHz_samples":float(start_delta*16384),
                "nearest_4kHz_grid_phase_offset_seconds":float(phase),
                "grid_comparison":"same_grid" if phase == 0 else "different_decimation_phase_no_pointwise_comparison",
                "acf_bit_identical":bool(np.array_equal(current["acf"][detector],baseline["acf"][detector])),
                "fp_delta":float(current["fp"][detector]-baseline["fp"][detector]),
                "fc_delta":float(current["fc"][detector]-baseline["fc"][detector])})
    reviewed = all(row["calculation_ast_matches"] for row in functions) and all(row["acf_bit_identical"] for row in comparisons)
    result = {"status":"REVIEWED_DIFFERENCES" if reviewed else "REVIEW_REQUIRED","source_commit":source["commit"],
        "function_comparison":functions,"start_overlap_comparison":comparisons,"input_manifest_sha256":sha256(manifest_path),
        "script_sha256":sha256(Path(__file__)),
        "limitations":["Input overlap and AST equality are not full dependency/calibration or original-private-raw provenance recovery",
                       "Antenna factors can vary with the different declared target times and are retained per start",
                       "Three comparisons have 61.03515625 microsecond grid-phase offsets, not a missing bit-identical match caused by numerical tolerance",
                       "Source Data.condition rolls time/data by nearest-target index modulo ds before decimation; start comparisons are not pure common-grid crops",
                       "No interpolation, grid relabeling or source modification was applied to the fitted inputs"]}
    out = ROOT/"data/derived/gw250114-reference"/datetime.now(timezone.utc).strftime("multimode_provenance_%Y%m%dT%H%M%S%fZ")
    out.mkdir(exist_ok=False)
    (out/"summary.json").write_text(json.dumps(result,indent=2)+"\n")
    (out/Path(__file__).name).write_bytes(Path(__file__).read_bytes())
    print(json.dumps({"output":str(out),**result},indent=2))
    if not reviewed:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
