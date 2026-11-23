import unittest
import sympy as s


class NormalGeometricContactTests(unittest.TestCase):
    def setUp(self):
        self.z, self.p, self.t1, self.t2, self.t3, self.l1, self.L = s.symbols('z p T1 T2 T3 L1 L')
        z, p, t1, t2, t3, l1 = self.z, self.p, self.t1, self.t2, self.t3, self.l1
        self.rnn = z*t1-z*z*t2
        self.r = 4*z*t1-2*z*z*t2
        self.nr = -4*z*t1+2*z**3*t3+2*z**3*(l1-p*p*t1)
        self.div = z**3*(l1-p*p*t1)
        self.lap_k = z*p*p*t1

    def test_log_geometry(self):
        z, p, t1, t2, t3, l1 = self.z, self.p, self.t1, self.t2, self.t3, self.l1
        geometry = self.lap_k/(128*s.pi*z)+(2*self.r+self.nr+self.div)/(64*s.pi*z**3)
        c2 = t3/16-t2/(8*z)+t1/(8*z*z)-5*p*p*t1/64+3*l1/32
        self.assertEqual(s.simplify(geometry-c2/(2*s.pi)), 0)

    def test_finite_geometry_without_double_counting(self):
        z, p, t1, t2, t3, l1, L = self.z, self.p, self.t1, self.t2, self.t3, self.l1, self.L
        geometry = ((5*self.rnn+(3*L-7)*self.r)/(96*s.pi*z**3)
                    +(L-s.Rational(11, 6))*self.nr/(64*s.pi*z**3)
                    +(6*L+7)*self.div/(384*s.pi*z**3)
                    +(2*L-3)*self.lap_k/(256*s.pi*z))
        c2_uniform = t3/16-t2/(8*z)+t1/(8*z*z)
        jet = L*c2_uniform/(2*s.pi)-11*t3/(192*s.pi)+3*t2/(32*s.pi*z)-t1/(8*s.pi*z*z)
        nonuniform = (7-10*L)*p*p*t1/(256*s.pi)+(6*L-5)*l1/(128*s.pi)
        self.assertEqual(s.simplify(geometry-jet-nonuniform), 0)


if __name__ == '__main__':
    unittest.main()
