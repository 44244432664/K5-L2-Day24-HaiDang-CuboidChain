"""Synthetic tests for draft safety, rotated duplicate flags and QC quotas."""
import importlib.util
import math
from pathlib import Path
import sys
import unittest

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from prepare_review import provisional_sample, draft_bottom, load_checks


class AutomationTest(unittest.TestCase):
    def setUp(self):
        self.checks = load_checks()
        self.box = dict(frame="s01f00", id="1", cls="Car", x=0., y=0., z=1.25,
                        l=4.4, w=1.8, h=1.5, yaw=0., occluded=False)

    def test_front_rear_ambiguity_is_not_resolved_by_pca(self):
        rng = np.random.default_rng(2)
        pts = np.c_[rng.uniform(-2, 2, 300), rng.uniform(-.1, .1, 300), np.ones(300)]
        for yaw in (0., math.pi):
            box = dict(self.box, yaw=yaw)
            self.assertEqual(self.checks.rule_axis(box, self.checks.Context(pts, [box])), [])

    def test_duplicate_needs_vertical_overlap(self):
        first = dict(self.box, yaw=.6)
        other = dict(first, id="2", x=.1)
        ctx = self.checks.Context(np.empty((0, 4)), [first, other])
        self.assertEqual(self.checks.rule_duplicate(first, ctx), ["E6"])
        other["z"] += 3
        self.assertEqual(self.checks.rule_duplicate(first, ctx), [])

    def test_ground_draft_needs_support_and_preserves_dimensions(self):
        rng = np.random.default_rng(7)
        ground = np.c_[rng.uniform(-4,4,5000), rng.uniform(-3,3,5000), np.zeros(5000)]
        obj = np.c_[rng.uniform(-2,2,300), rng.uniform(-.8,.8,300), rng.uniform(.65,1.5,300)]
        ctx = self.checks.Context(np.vstack([ground,obj]), [self.box])
        original = self.box.copy()
        proposal = draft_bottom(self.box,ctx)
        self.assertIsNotNone(proposal)
        self.assertAlmostEqual(proposal["z"], .75)
        self.assertEqual(self.box, original)
        self.assertIsNone(draft_bottom(self.box, self.checks.Context(np.empty((0,3)),[self.box])))

    def test_sample_is_unique_reproducible_and_stratified(self):
        populations, hard = {}, set()
        for i in range(1,6):
            frame = f"s0{i}f00"
            hard.add(frame)
            populations[f"L{i}"] = [dict(self.box, id=str(j), frame=frame if j<4 else f"s0{i}f01",
                                          x=float(j*2), cls="Bus" if j==5 else "Car") for j in range(24)]
        sample = provisional_sample(populations,hard)
        self.assertEqual(sample,provisional_sample(populations,hard))
        self.assertEqual(len({(p,b['frame'],b['id']) for p,b in sample}),60)
        for part in populations:
            subset = [b for p,b in sample if p==part]
            self.assertEqual(len(subset),12)
            self.assertGreaterEqual(sum(b['frame'] in hard for b in subset),2)
            self.assertTrue(any(b['cls']=='Bus' for b in subset))
            self.assertTrue(any(b['x']>30 for b in subset))


if __name__ == "__main__":
    unittest.main()
