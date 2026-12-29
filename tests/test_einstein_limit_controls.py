"""Exact examples distinguishing closure, boundary loss and uniform reserves."""
from fractions import Fraction as Q
import unittest


def moment(atoms, degree):
    return sum(mass * t**degree for t, mass in atoms.items())


class LimitControls(unittest.TestCase):
    def test_first_moment_escapes(self):
        for n in (2, 10, 10**12):
            atoms = {n: Q(1, n)}
            mass, first, second = (moment(atoms, k) for k in range(3))
            self.assertEqual((mass, first), (Q(1, n), 1))
            self.assertEqual(second, n)
            self.assertEqual(first**2, mass * second)
        self.assertEqual(moment({}, 1), 0)

    def test_open_boundary_loss_without_escape(self):
        for n in (2, 10, 10**12):
            atoms = {1 + Q(1, n): 1}
            self.assertGreater(min(atoms), 1)
            self.assertLessEqual(moment(atoms, 2), 4)
            self.assertEqual(moment(atoms, 1) - moment(atoms, 0), Q(1, n))
        self.assertEqual(moment({1: 1}, 1) - moment({1: 1}, 0), 0)

    def test_reserve_failure_can_leave_a_solution(self):
        # Require unit mass and mean 1/4 on [0,1]. Reserve an atom at 1.
        feasible = {0: Q(3, 4), 1: Q(1, 4)}
        target = moment(feasible, 1)
        self.assertEqual(moment(feasible, 0), 1)
        self.assertEqual(target, Q(1, 4))
        self.assertLess(target - Q(1, 2) * moment({1: 1}, 1), 0)
        # F(t) = 1 - t vanishes on the reserve. A requested mean of 2
        # violates this row even when no reserve is required.
        self.assertEqual(moment({1: 1}, 0) - moment({1: 1}, 1), 0)
        self.assertLess(moment(feasible, 0) - 2, 0)

    def test_reserve_bound_is_attained_at_each_order(self):
        for scale in (Q(1), Q(1, 2)):
            fixed = {}
            for d in range(1, 61):
                fixed[Q(1, d)] = scale / 2**d
                # F is one off the fixed sites, zero on them.
                bound = 1 - sum(fixed.values())
                self.assertEqual(bound, (1 - scale) + scale / 2**d)
                trial = {**fixed, 0: bound}
                self.assertEqual(moment(trial, 0), 1)
                self.assertGreater(min(trial.values()), 0)
                self.assertEqual(trial[0] >= Q(1, 2), scale < 1 or d == 1)


if __name__ == "__main__":
    unittest.main()
