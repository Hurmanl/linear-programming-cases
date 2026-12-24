import unittest
from cases import CASES, solve


class Classification(unittest.TestCase):
    def test_status(self):
        self.assertEqual([solve(*p).status for p in CASES.values()], [2, 0, 3])

    def test_endpoints(self):
        p, a, b = CASES["Parallel objective"]
        for x, y in [(3, 7), (4, 5)]:
            self.assertTrue(all(i*x + j*y <= bound for (i, j), bound in zip(a, b)))
            self.assertAlmostEqual(p[0]*x + p[1]*y, -solve(p, a, b).fun)

    def test_added_limit(self):
        p, a, b = CASES["Missing cap"]
        self.assertEqual(-solve(p, a + [[0, 1]], b + [7]).fun, 77)
