#!/usr/bin/env python3
"""Close the predeclared ladder, without extrapolating an error bound."""
import json
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT,digest

OUT=ROOT/'data/derived/pulsar-sep-convergence-final-v1'


def audit():
    paths=[ROOT/'data/derived/pulsar-sep-controls-v1/interpolation/residuals.tsv',
           ROOT/'data/derived/pulsar-sep-convergence-v1/interpolation/residuals.tsv',
           OUT/'interpolation/residuals.tsv']
    arrays=[np.genfromtxt(p,names=True) for p in paths]
    errors=arrays[0]['error_us']
    if any(not np.array_equal(a['error_us'],errors) or not np.all(np.isfinite(a['residual_us'])) for a in arrays):
        raise ValueError('Errors/finite gate')
    steps=[float(np.linalg.norm((b['residual_us']-a['residual_us'])/errors)) for a,b in zip(arrays,arrays[1:])]
    return dict(interpolation_500_to_1000_norm=steps[0],interpolation_1000_to_2000_norm=steps[1],
                successive_ratio=steps[1]/steps[0],final_step_within_budget=steps[1]<=8.029112705927762e-5,
                convergence_established=False,stop_automatic_refinement=True,
                stop_reason='Predeclared interpolation ladder exhausted; no certified error bound',
                hashes={str(p.relative_to(ROOT)):digest(p) for p in paths})


if __name__=='__main__':
    result=audit()
    with (OUT/'ladder.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
