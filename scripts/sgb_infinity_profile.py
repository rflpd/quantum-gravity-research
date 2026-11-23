"""Diagnostic infinity projection with zero horizon value and radial slope."""
import mpmath as mp
from sgb_spectral_precision_audit import polynomial_jets


def boundary_data(coeff):
    values = [[mp.fsum(mp.mpf(float(v))*(-1)**i for i,v in enumerate(field[:,j]))
               for j in range(coeff.shape[2])] for field in coeff]
    slopes = [[mp.fsum(mp.mpf(float(v))*2*(-1)**(i+1)*i*i for i,v in enumerate(field[:,j]))
               for j in range(coeff.shape[2])] for field in coeff]
    return values,slopes,values[2][0]


def defects(data,rp,u):
    values,slopes,c = data
    polynomials = polynomial_jets(u,2*(len(values[0])-1),'legendre')
    desired_values = (0,-c/2,c,c)
    desired_slopes = (-c/rp,None,-c/rp,-c/rp)
    result = []
    for f in range(4):
        value = [mp.fsum(v*polynomials[2*j][k] for j,v in enumerate(values[f])) for k in range(3)]
        slope = [mp.fsum(v*polynomials[2*j][k] for j,v in enumerate(slopes[f])) for k in range(3)]
        dv = [(desired_values[f] if k==0 else 0)-value[k] for k in range(3)]
        ds = ([mp.mpf(0)]*3 if desired_slopes[f] is None else
              [(desired_slopes[f] if k==0 else 0)-slope[k] for k in range(3)])
        result.append((dv,ds))
    return result


def infinity_jets(defect,x,rp,root):
    xh = rp/root
    q = x/xh
    f,fx,fxx = 1-3*q*q+2*q**3,(-6*q+6*q*q)/xh,(-6+12*q)/(xh*xh)
    g,gx,gxx = x*(1-q)**2,1-4*q+3*q*q,(-4+6*q)/xh
    result = []
    for v,s in defect:
        value = v[0]*f+s[0]*g
        dx = v[0]*fx+s[0]*gx
        dxx = v[0]*fxx+s[0]*gxx
        du = v[1]*f+s[1]*g
        dxu = v[1]*fx+s[1]*gx
        duu = v[2]*f+s[2]*g
        result.extend((value,-x*x/rp*dx,du,(x**4*dxx+2*x**3*dx)/rp**2,-x*x/rp*dxu,duu))
    return result
