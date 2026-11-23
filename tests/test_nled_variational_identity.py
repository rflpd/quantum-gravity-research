import unittest

import mpmath as mp


class VariationalIdentityTests(unittest.TestCase):
    def setUp(self):
        context = mp.workdps(45)
        context.__enter__()
        self.addCleanup(context.__exit__, None, None, None)

    def matrices(self, x, model):
        P = mp.matrix([[2+x*x, x/7], [x/7, 3+x*x/2]])
        B = mp.matrix([[x/5, 1+x/3], [-2+x*x/7, -x/4]])
        C = mp.matrix([[mp.cos(x), x*x/9], [x*x/9, 2-mp.sin(x)]])
        if model:
            P += mp.matrix([[x/8, x*x/11], [x*x/11, -x/9]])
            B += mp.matrix([[x*x/6, x/8], [-x/9, -x*x/7]])
            C += mp.matrix([[x/5, mp.sin(x)/8], [mp.sin(x)/8, x*x/6]])
        return P, B, C

    def phi(self, x):
        return mp.matrix([1+x+x*x/3, mp.sin(x)+x/2])

    def psi(self, x):
        return mp.matrix([mp.exp(x/3), 2-x+x**3/5])

    def derivative(self, function, x):
        sample = function(x)
        return mp.matrix([[mp.diff(lambda y: function(y)[i, j], x) for j in range(sample.cols)]
                          for i in range(sample.rows)])

    def momentum(self, field, x, model):
        P, B, _ = self.matrices(x, model)
        return P*self.derivative(field, x)+B*field(x)

    def operator(self, field, x, model):
        _, B, C = self.matrices(x, model)
        return -self.derivative(lambda y: self.momentum(field, y, model), x)+B.T*self.derivative(field, x)+C*field(x)

    def current(self, x):
        return (self.phi(x).T*self.momentum(self.psi, x, 1)
                - self.momentum(self.phi, x, 0).T*self.psi(x))[0]

    def insertion(self, x):
        dP, dB, dC = [b-a for a, b in zip(self.matrices(x, 0), self.matrices(x, 1))]
        a, da, b, db = self.phi(x), self.derivative(self.phi, x), self.psi(x), self.derivative(self.psi, x)
        return (da.T*dP*db+da.T*dB*b+a.T*dB.T*db+a.T*dC*b)[0]

    def residual_terms(self, x):
        return (-self.phi(x).T*self.operator(self.psi, x, 1)
                + self.operator(self.phi, x, 0).T*self.psi(x))[0]

    def test_off_shell_local_identity(self):
        for x in map(mp.mpf, ('.2', '.6', '1.1')):
            residual = mp.diff(self.current, x)-self.insertion(x)-self.residual_terms(x)
            self.assertLess(abs(residual), mp.mpf('1e-38'))

    def test_finite_interval_including_endpoints(self):
        a, b = mp.mpf('.2'), mp.mpf('.8')
        integral = mp.quad(lambda x: self.insertion(x)+self.residual_terms(x), [a, b])
        boundary = self.current(b)-self.current(a)
        self.assertLess(abs(integral-boundary), mp.mpf('1e-38'))
        self.assertGreater(abs(boundary), mp.mpf('.01'))

    def test_on_shell_constant_matrix_exponentials(self):
        P0, B0, C0 = (mp.matrix([[2, 0], [0, 3]]), mp.matrix([[0, 1], [-1, 0]])/7,
                      mp.matrix([[-1, mp.mpf('.2')], [mp.mpf('.2'), -2]]))
        P1 = P0+mp.matrix([[mp.mpf('.1'), mp.mpf('.03')], [mp.mpf('.03'), mp.mpf('-.1')]])
        B1 = B0+mp.matrix([[mp.mpf('.04'), mp.mpf('.07')], [mp.mpf('-.06'), mp.mpf('.02')]])
        C1 = C0+mp.matrix([[mp.mpf('.05'), mp.mpf('.03')], [mp.mpf('.03'), mp.mpf('-.04')]])
        matrices = ((P0, B0, C0), (P1, B1, C1))
        generators = []
        for P, B, C in matrices:
            A = mp.matrix(4)
            A[0:2, 2:4] = mp.eye(2)
            A[2:4, 0:2] = P**-1*C
            A[2:4, 2:4] = P**-1*(B.T-B)
            generators.append(A)
        initial = mp.matrix([[1, 0], [0, 1], [1j, mp.mpf('.2')], [mp.mpf('.1'), 2j]])
        def state(x, model):
            y = mp.expm(generators[model]*x)*initial
            return y[0:2, :], y[2:4, :]
        def current(x):
            a, da = state(x, 0)
            b, db = state(x, 1)
            return a.T*(P1*db+B1*b)-(P0*da+B0*a).T*b
        def insertion(x):
            a, da = state(x, 0)
            b, db = state(x, 1)
            return da.T*(P1-P0)*db+da.T*(B1-B0)*b+a.T*(B1-B0).T*db+a.T*(C1-C0)*b
        x = mp.mpf('.3')
        error = self.derivative(current, x)-insertion(x)
        self.assertLess(max(abs(v) for v in error), mp.mpf('1e-38'))
        # Symmetric B changes momentum/boundary terms even when it drops out of a constant bulk operator.
        self.assertGreater(max(abs(v) for v in current(0)), mp.mpf('.01'))


if __name__ == '__main__':
    unittest.main()
