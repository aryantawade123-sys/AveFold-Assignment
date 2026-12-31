import random
import unittest

from scheduler import dataset, greedy, score, solve, subset_dp, validate


class SchedulerTests(unittest.TestCase):
    def setUp(self):
        self.data = dataset()
        self.base = [(i, i // 6, i % 6) for i in range(24)]

    def test_baseline(self):
        self.assertFalse(validate(self.data, self.base))
        for strategy, points, checks in [(greedy, 8, 24), (subset_dp, 16, 272)]:
            rows, effort = solve(self.data, strategy)
            self.assertIsNotNone(rows)
            self.assertFalse(validate(self.data, rows))
            self.assertEqual((score(self.data, rows), effort), (points, checks))

    def test_missing(self):
        self.assertIn("missing", validate(self.data, self.base[:-1]))

    def test_duplicate(self):
        self.assertIn("duplicate", validate(self.data, self.base + self.base[:1]))

    def test_room(self):
        self.assertIn("room", validate(self.data, [(0, 1, 0)] + self.base[1:]))

    def test_speaker(self):
        self.assertIn("clash", validate(self.data, self.base + [(3, 1, 0)]))

    def test_capacity(self):
        self.assertIn("capacity", validate(self.data, [(6, 0, 0)]))

    def test_availability(self):
        self.assertIn("availability", validate(self.data, [(0, 0, 1)]))

    def test_reversed(self):
        self.assertIn("order", validate(self.data, [(0, 0, 3), (3, 0, 0)]))

    def test_simultaneous(self):
        self.assertIn("order", validate(self.data, [(0, 0, 0), (3, 0, 0)]))

    def test_unknown(self):
        self.assertIn("unknown", validate(self.data, [(24, 0, 0)]))

    def test_exact_capacity(self):
        self.data[23] = self.data[23]._replace(attendance=120)
        self.assertFalse(validate(self.data, self.base))

    def test_last_slot(self):
        self.data[23] = self.data[23]._replace(available={5})
        self.assertFalse(validate(self.data, self.base))

    def impossible(self, sid, **changes):
        self.data[sid] = self.data[sid]._replace(**changes)
        for strategy in (greedy, subset_dp):
            self.assertIsNone(solve(self.data, strategy)[0])

    def test_oversized(self):
        self.impossible(23, attendance=121)

    def test_no_slots(self):
        self.impossible(0, available=set())

    def test_cycle(self):
        self.impossible(0, prerequisite=3)

    def test_no_followup_slot(self):
        self.impossible(0, available={5})

    def test_randomized(self):
        rng = random.Random(42)
        wins = 0
        for case in range(100):
            with self.subTest(case=case):
                data = dataset(rng)
                scores = []
                for strategy in (greedy, subset_dp):
                    rows, _ = solve(data, strategy)
                    self.assertIsNotNone(rows)
                    self.assertFalse(validate(data, rows))
                    scores.append(score(data, rows))
                self.assertGreaterEqual(scores[1], scores[0])
                wins += scores[1] > scores[0]
        self.assertEqual(wins, 99)


if __name__ == "__main__":
    unittest.main()
