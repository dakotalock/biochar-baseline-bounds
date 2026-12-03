"""Sharp baseline carbon bounds and synthetic cases. Python 3.10+, no dependencies."""
import csv
import itertools
import math
import random
import sys
import unittest


def bounds(m, n, k):
    """Extrema of E[X**k] on [0,1] at a fixed pair of moments."""
    if not isinstance(k, int) or k < 3:
        raise ValueError("k must be an integer >= 3")
    if not (0 <= m <= 1 and m*m - 1e-14 <= n <= m + 1e-14):
        raise ValueError("infeasible moments: require m*m <= n <= m")
    n = min(m, max(m*m, n))
    if m == 0 or m == 1:
        return m, m
    b = n/m
    a = min(m, max(0.0, (m-n)/(1-m)))
    w = (m-a)/(1-a)
    return m*b**(k-1), w+(1-w)*a**k


def scenarios(out):
    w = csv.writer(out, lineterminator="\n")
    w.writerow(("status", "label", "year_5_stock", "year_10_stock", "horizon_years",
                "char_carbon_yield", "char_persistence", "process_emissions_Ceq_per_C",
                "project_net_Ceq_per_C", "baseline_low_C_per_C", "baseline_high_C_per_C",
                "net_low_kg_CO2e_per_t_C", "net_high_kg_CO2e_per_t_C", "stock_screen"))
    examples = (("near_homogeneous", .75, .565), ("unresolved_tail", .75, .60),
                ("slow_decay", .97, .95))
    for (name,m,n), y,p,e in itertools.product(examples, (.25,.35,.45),
                                                (.63,.72,.82), (.015,.035,.08)):
        lo, hi = bounds(m,n,20)
        q = y*p-e
        decision = "positive" if q > hi else "negative" if q < lo else "not_resolved"
        unit = 1000*44/12
        w.writerow(("synthetic", name, m, n, 100, y, p, e, f"{q:.6f}", f"{lo:.8f}",
                    f"{hi:.8f}", f"{unit*(q-hi):.3f}", f"{unit*(q-lo):.3f}", decision))


class Tests(unittest.TestCase):
    def test_extrema_attain_bounds(self):
        for m,n in ((.75,.565),(.75,.60),(.97,.95),(.3,.3),(.6,.36)):
            lo,hi=bounds(m,n,20)
            a,b=(m-n)/(1-m),n/m
            for points, expected in ((((0,1-m/b),(b,m/b)),lo),
                                     (((a,(1-m)/(1-a)),(1,(m-a)/(1-a))),hi)):
                for k,moment in ((0,1),(1,m),(2,n),(20,expected)):
                    self.assertAlmostEqual(sum(w*x**k for x,w in points),moment)

    def test_random_mixtures(self):
        rng=random.Random(2042)
        for _ in range(500):
            xs=[rng.random() for _ in range(5)]
            ws=[rng.random() for _ in xs]
            def moment(k):
                return math.fsum(w*x**k for x,w in zip(xs,ws))/math.fsum(ws)
            for k in (3,4,10,20,100):
                lo,hi=bounds(moment(1),moment(2),k)
                self.assertLessEqual(lo-1e-13,moment(k))
                self.assertGreaterEqual(hi+1e-13,moment(k))

    def test_consistency_and_edges(self):
        self.assertEqual(bounds(0,0,3),(0,0))
        self.assertEqual(bounds(1,1,3),(1,1))
        with self.assertRaises(ValueError):
            bounds(.75,.50,20)
        with self.assertRaises(ValueError):
            bounds(.75,.60,2)


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        unittest.main(argv=[sys.argv[0]])
    elif len(sys.argv) == 1:
        scenarios(sys.stdout)
    else:
        raise SystemExit("usage: python3 bounds.py [--test]")
