import sys
from pathlib import Path
import unittest

import numpy as np
from scipy.integrate import quad

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from holographic_bulk_lapse_source import probe
from holographic_bulk_lapse_weak import weak_pair
from holographic_bulk_heat_preparation import GAP


class WeakLapseTests(unittest.TestCase):
    def test_adaptive_strong_weak_pairing(self):
        for x,u in ((.1,.004),(.4,.009),(-.3,.012)):
            def values(y):
                F,Fy,lapF = probe(np.array(x),np.array(y))
                Fxx = (x*x/.5**4-1/.5**2)*F
                g = np.exp(-(y+.15)**2/(2*.13**2))
                gy = -(y+.15)*g/.13**2
                gyy = ((y+.15)**2/.13**4-1/.13**2)*g
                G = np.exp(-((x-.1)**2+(y+GAP)**2)/(4*u))/(4*np.pi*u)
                Gy = -(y+GAP)*G/(2*u)
                Gyy = ((y+GAP)**2/(4*u*u)-1/(2*u))*G
                strong = g*(-2*F*Gyy-2*Fy*Gy-.5*lapF*G)
                weak = weak_pair(F,Fxx,g,gy,gyy,G,Gy,Gyy)
                return strong,weak
            strong = quad(lambda y:values(y)[0],-GAP/4,GAP/4,epsabs=1e-12)[0]
            weak = quad(lambda y:values(y)[1],-GAP/4,GAP/4,epsabs=1e-12)[0]
            self.assertLess(abs(strong/weak-1),1e-9)


if __name__ == '__main__':
    unittest.main()
