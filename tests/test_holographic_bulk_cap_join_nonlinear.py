"""Differentiate the nonlinear metric action independently of H1 assembly."""
import sys
from pathlib import Path
import unittest
import numpy as np

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_cap_join_variation import operator_grid,bump


def nonlinear_energy(p,axes,spacing,epsilon):
    shape = p.shape
    value = 0.
    def v(point):
        z,_,y = point
        return z*z*np.exp(-z*z)*float(bump(y))
    for index in np.ndindex(shape):
        point = np.array([axes[a][index[a]] for a in range(3)])
        z,_,y = point
        derivative = (2*z-2*z**3)*np.exp(-z*z)*float(bump(y))
        potential = -epsilon*derivative/(4*z*np.sqrt(1+epsilon*v(point)))
        value += .5*potential*p[index]**2
        for axis,h in enumerate(spacing):
            if index[axis]+1<shape[axis]:
                neighbor = list(index); neighbor[axis]+=1
                midpoint = point.copy(); midpoint[axis]+=h/2
                coefficient = (1+epsilon*v(midpoint))**(-.5 if axis==1 else .5)
                value += .5*coefficient*(p[index]-p[tuple(neighbor)])**2/h**2
            for edge in (-1,1):
                if (edge==-1 and index[axis]==0) or (edge==1 and index[axis]==shape[axis]-1):
                    midpoint = point.copy(); midpoint[axis]+=edge*h/2
                    coefficient = (1+epsilon*v(midpoint))**(-.5 if axis==1 else .5)
                    value += .5*coefficient*p[index]**2/h**2
    return value


class NonlinearJoinActionTests(unittest.TestCase):
    def test_action_derivative(self):
        H,V,axes,spacing,indices = operator_grid((3,5,19))
        z,x,y = np.meshgrid(*axes,indexing='ij')
        probes = [np.sin(np.pi*z/2)*np.cos(np.pi*x/6)*np.exp(-y*y),
                  np.random.default_rng(823).normal(size=indices.shape)]
        for field in probes:
            p = field.ravel()
            self.assertAlmostEqual(nonlinear_energy(field,axes,spacing,0.),float(p@(H@p))/2,places=9)
            step = 1e-4
            direct = (nonlinear_energy(field,axes,spacing,step)-nonlinear_energy(field,axes,spacing,-step))/(2*step)
            predicted = float(p@(V@p))/2
            self.assertLess(abs(direct-predicted)/max(abs(predicted),1e-12),1e-7)


if __name__ == '__main__':
    unittest.main()
