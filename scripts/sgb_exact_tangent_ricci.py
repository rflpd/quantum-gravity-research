"""Exact rational directional derivative of the stationary mixed Ricci tensor."""
from fractions import Fraction
from itertools import product
import sympy as s


class Tangent:
    def __init__(self,value=0,derivative=0):
        self.v,self.d = Fraction(value),Fraction(derivative)

    def __add__(self,other):
        other = other if isinstance(other,Tangent) else Tangent(other)
        return Tangent(self.v+other.v,self.d+other.d)

    __radd__ = __add__

    def __neg__(self):
        return Tangent(-self.v,-self.d)

    def __sub__(self,other):
        return self+-other if isinstance(other,Tangent) else self+(-Tangent(other))

    def __mul__(self,other):
        other = other if isinstance(other,Tangent) else Tangent(other)
        return Tangent(self.v*other.v,self.d*other.v+self.v*other.d)

    __rmul__ = __mul__

    def __truediv__(self,other):
        return self*Fraction(1,other)


def linear_ricci(background,perturbation):
    idx = range(4)
    g = s.Matrix(4,4,background[:16])
    inverse = g.inv()
    h = s.Matrix(4,4,perturbation[:16])
    derivative_inverse = -inverse*h*inverse
    gi = {(i,j):Tangent(inverse[i,j],derivative_inverse[i,j]) for i,j in product(idx,repeat=2)}
    values = [Tangent(v,w) for v,w in zip(background,perturbation)]
    dg = {key:Tangent() for key in product(idx,repeat=3)}
    ddg = {key:Tangent() for key in product(idx,repeat=4)}
    for k in (1,2):
        for i,j in product(idx,repeat=2):
            dg[k,i,j] = values[16+(k-1)*16+4*i+j]
            for l in (1,2):
                ddg[k,l,i,j] = values[48+((k-1)*2+l-1)*16+4*i+j]
    dgi = {(k,i,j):-sum(gi[i,b]*dg[k,b,c]*gi[c,j] for b,c in product(idx,repeat=2)) for k,i,j in product(idx,repeat=3)}
    gamma,dgamma = {},{}
    for i,j,k in product(idx,repeat=3):
        gamma[i,j,k] = sum(gi[i,l]*(dg[j,l,k]+dg[k,l,j]-dg[l,j,k]) for l in idx)/2
        for q in idx:
            dgamma[q,i,j,k] = sum(dgi[q,i,l]*(dg[j,l,k]+dg[k,l,j]-dg[l,j,k])
                +gi[i,l]*(ddg[q,j,l,k]+ddg[q,k,l,j]-ddg[q,l,j,k]) for l in idx)/2
    ricci = {}
    for i,j in product(idx,repeat=2):
        ricci[i,j] = sum(dgamma[k,k,j,i]-dgamma[j,k,k,i]
            +sum(gamma[k,k,l]*gamma[l,j,i]-gamma[k,j,l]*gamma[l,k,i] for l in idx) for k in idx)
    return [[sum(ricci[i,k]*gi[k,j] for k in idx).d for j in idx] for i in idx]
