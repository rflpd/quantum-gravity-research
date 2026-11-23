from pathlib import Path
import sys
import unittest

import mpmath as mp
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'scripts'))
from direct_wave_plunge import constants
from direct_wave_source_operator import coefficients, apply_reduced
from direct_wave_regular_source import regular_source


class RegularSourceTest(unittest.TestCase):
    def test_algebra_in_resolved_region(self):
        c = constants(.7)
        for omega in (-.5, .5, .7):
            for gap in np.geomspace(1e-5, .1, 20):
                r, a = c['rp']+gap, .7
                delta = r*r-2*r+a*a
                star = r+c['rp']/np.sqrt(.51)*np.log((r-c['rp'])/2)-(2-c['rp'])/np.sqrt(.51)*np.log((r-(2-c['rp']))/2)
                kh = omega-a/c['rp']
                phase = np.exp(-1j*kh*star)
                h, hp = .8+.3j, -.2+.1j
                radial = delta**2*phase*h
                derivative = phase*delta*((4*(r-1)-1j*kh*(r*r+a*a))*h+delta*hp)
                coef = coefficients(r, a, c['energy'], c['angular'], omega, 2, 4., .4, -.8)
                expected = apply_reduced(coef, radial, derivative)
                actual = regular_source(gap, a, c['energy'], c['angular'], omega, 2, 4., .4, -.8, h, hp)
                self.assertLess(abs(actual/expected-1), 1e-8)

    def test_unresolved_gap_high_precision_reference(self):
        # Independent direct singular expression, evaluated with enough precision
        # that r-r_plus retains the gap and cancellation is resolved.
        with mp.workdps(80):
            a, gap, omega = mp.mpf('.7'), mp.mpf('1e-30'), mp.mpf('-.5')
            c = constants(.7)
            e, l = mp.mpf(c['energy']), mp.mpf(c['angular'])
            rp, rm = 1+mp.sqrt(1-a*a), 1-mp.sqrt(1-a*a)
            r = rp+gap
            delta = r*r-2*r+a*a
            p, bcap = e*(r*r+a*a)-a*l, l-a*e
            cap = r*r+bcap*bcap
            v = mp.sqrt(p*p-delta*cap)
            tcap = a*bcap+(r*r+a*a)*p/delta
            b, k = a*omega-2, (r*r+a*a)*omega-2*a
            norm = mp.sqrt(2*mp.pi)*tcap
            s0, s1, lam = mp.mpf('.4'), mp.mpf('-.8'), 4
            lang = s1+b*s0
            nn = -cap**2/(2*norm*(p+v)**2)*((2*b-2j*a/r)*lang-lam*s0)
            mn = 1j*bcap*cap*lang/(norm*(p+v))
            mm = bcap*bcap*s0/(2*norm)
            q0 = nn+mn*(1j*k/delta+2/r)+mm*(-(2*k*k+2j*(r-1)*k)/delta**2+(8j*omega*r+lam+2j*a*b/r)/delta)
            q1 = -mn+2*mm*((r-1-1j*k)/delta-1/r)
            star = r+rp/mp.sqrt(1-a*a)*mp.log(gap/2)-rm/mp.sqrt(1-a*a)*mp.log((r-rm)/2)
            kh = omega-a/rp
            phase = mp.exp(-1j*kh*star)
            expected = q0*delta**2*phase+q1*delta*phase*(4*(r-1)-1j*kh*(r*r+a*a))
            actual = regular_source(1e-30, .7, c['energy'], c['angular'], -.5, 2, 4., .4, -.8, 1., 0.)
            self.assertLess(abs(actual/complex(expected)-1), 1e-12)


if __name__ == '__main__':
    unittest.main()
