#!/usr/bin/env python3
"""Separate anisotropic Fourier refinement; frozen v1 remains unchanged."""
from pathlib import Path
import numpy as np
import holographic_bulk_regulated_coincidence as core
from holographic_bulk_continuum_collar import cap_transform, momentum_grid
from holographic_bulk_collar_smear_transport import CollarWeight
from holographic_bulk_metric import source_grid


class RefinedPreparation(core.PolarizedPreparation):
    def __init__(self, source=8, order=16, radial_order=36, transition=64):
        self.weight=CollarWeight(.04,.4,radial_order)
        bx,by,w=source_grid(source,2*source)
        self.bx=np.tile(bx,2)
        self.by=np.concatenate((by,-by))
        self.weights=np.tile(w,2)
        self.k,self.wk=momentum_grid(48.,4.,12)
        self.q,self.wq=momentum_grid(512.,8.,order)
        fy=cap_transform(self.q,by,order=transition)
        self.fy=np.concatenate((fy,fy.conj()))
        p=np.hypot(self.k[:,None],self.q[None,:])
        self.shape=p.shape
        self.unique,self.inverse=np.unique(p,return_inverse=True)


def main():
    original_inputs=core.inputs
    def refined_inputs():
        result=original_inputs()
        names=['scripts/holographic_bulk_regulated_coincidence_refined.py',
               'docs/holographic_bulk_regulated_coincidence_refinement_20261024.md',
               'data/derived/holographic-bulk-regulated-coincidence-v1/report.json',
               'data/derived/holographic-bulk-regulated-source-inversion-v1/report.json']
        result.update({n:core.sha(core.ROOT/n) for n in names})
        return result
    core.inputs=refined_inputs
    core.OUT=core.ROOT/'data/derived/holographic-bulk-regulated-coincidence-v2'
    core.SETTINGS=((8,16,24),(12,24,36))
    core.PolarizedPreparation=RefinedPreparation
    core.main()


if __name__=='__main__':
    main()
