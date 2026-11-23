#!/usr/bin/env python3
"""Successive-step diagnostics, not an assumed extrapolation error bound."""
import json
from pathlib import Path
import numpy as np
from pulsar_sep_stage import ROOT, digest

OUT=ROOT/'data/derived/pulsar-sep-convergence-v1'


def audit():
    paths={'base':ROOT/'data/derived/pulsar-sep-baseline-v1/residuals.tsv'}
    for name in ('tolerance','interpolation'):
        paths[name+'1']=ROOT/'data/derived/pulsar-sep-controls-v1'/name/'residuals.tsv'
        paths[name+'2']=OUT/name/'residuals.tsv'
    paths['joint']=OUT/'joint/residuals.tsv'
    arrays={name:np.genfromtxt(path,names=True) for name,path in paths.items()}
    errors=arrays['base']['error_us']
    for arr in arrays.values():
        if not np.array_equal(arr['error_us'],errors) or not np.all(np.isfinite(arr['residual_us'])):
            raise ValueError('Errors/finite gate')
    result={}
    for name in ('tolerance','interpolation'):
        first=(arrays[name+'1']['residual_us']-arrays['base']['residual_us'])/errors
        second=(arrays[name+'2']['residual_us']-arrays[name+'1']['residual_us'])/errors
        n1=float(np.linalg.norm(first)); n2=float(np.linalg.norm(second))
        result[name]=dict(first_step_norm=n1,second_step_norm=n2,
                          successive_ratio=n2/n1,shrinking=n2<n1,
                          below_frozen_norm_budget=n2<=8.029112705927762e-5)
    r={name:arr['residual_us'] for name,arr in arrays.items()}
    interaction=r['joint']-r['tolerance2']-r['interpolation2']+r['base']
    result['joint_nonadditivity_norm']=float(np.linalg.norm(interaction/errors))
    result['convergence_established']=False
    result['stop_automatic_refinement']=any(not result[name]['shrinking'] for name in ('tolerance','interpolation'))
    result['hashes']={str(path.relative_to(ROOT)):digest(path) for path in paths.values()}
    return result


if __name__=='__main__':
    result=audit()
    with (OUT/'ladder.json').open('x') as stream:
        json.dump(result,stream,indent=2);stream.write('\n')
    print(json.dumps(result,indent=2))
