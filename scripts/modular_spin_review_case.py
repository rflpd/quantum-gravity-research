"""Prepare a neutral single-candidate JSON brief on stdout for an internal referee."""
import json
from pathlib import Path
from decimal import Decimal
import sys


def prepare(raw):
    coeffs=raw['coeff']
    if raw['P']!=80 or len(coeffs)!=119 or not all(isinstance(c,str)
            and len(c)<=800 and Decimal(c).is_finite() for c in coeffs):
        raise ValueError('expected 119 finite decimal coefficients at P=80')
    return dict(
        question='Can a positive rescaling certify W>0? Seek a counterexample or a proof. An unresolved verdict is allowed.',
        assumptions='cL=cR=64, compact unitary Virasoro-only, unique vacuum. Non-vacuum Delta>=8, |J|<=Delta, J integer.',
        observable='W=sum d exp(-2*pi*Delta) over all 8<=Delta<9 with J!=0. Multiplicities d are positive.',
        convention='t=Delta-21/4, x=4*pi*t. First 80 multiply L_1,...,L_159 (odd indices); remaining 39 multiply (2J^2-t^2)L_m^(4)(x), m=1,3,...,77.',
        output='Give first verdict and evidence for vacuum sign, normalization and full allowed domain. State prior exposure and limitations.',
        coefficients=coeffs)


if __name__=='__main__':
    print(json.dumps(prepare(json.loads(Path(sys.argv[1]).read_text())),indent=2))
