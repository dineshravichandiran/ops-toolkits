import unittest, json
from pathlib import Path
from queue_check import assess

class QueueTest(unittest.TestCase):
    cases=json.loads(Path(__file__).with_name("cases.json").read_text())
    def test_samples(self):
        for row,expected in zip(self.cases,["Scheduled","Processing, backlog growing by 40","Possible stall","Check worker","Check output","Inspect first","Collect worker"]):
            with self.subTest(case=row["id"]):
                self.assertTrue(assess(row).startswith(expected))
    def test_boundary(self):
        self.assertIn("Observe",assess(dict(self.cases[2],oldest_age=14)))
        self.assertIn("stall",assess(dict(self.cases[2],oldest_age=15)))
    def test_bad_counts(self):
        self.assertIn("valid",assess(dict(self.cases[1],completed=-1)))
    def test_no_evidence(self):
        self.assertIn("missing",assess({}))
