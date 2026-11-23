"""Factored radial evaluation of the existing linear boundary profiles."""


def radial_profiles(p,r):
    z = p/r
    f = (z*z*(3-2*z),-6*z*z*(1-z)/r,6*z*z*(3-4*z)/(r*r))
    g = (p*z*z*(1-z),z**3*(3*z-2),6*z**3*(1-2*z)/r)
    return f,g


def product_jets(radial,angular):
    v,dr,drr = radial
    d,du,duu = angular
    return [v*d,dr*d,v*du,drr*d,dr*du,v*duu]


def correction(data,p,r):
    null,slope,omega,_ = data
    e,b,c = omega
    f,g = radial_profiles(p,r)
    terms = (product_jets(f,null),product_jets(g,slope),product_jets(f,b),product_jets(g,c))
    h1 = [sum(values) for values in zip(*terms)]
    return h1+product_jets(f,e)+[0]*12
