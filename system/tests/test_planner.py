import datetime as dt
import json
from pathlib import Path
import sys
import tempfile
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import planner


NODES = [
    dict(id="a", topic="基础", stage="一", prerequisites=[], urls=["https://a.example", "https://b.example"]),
    dict(id="b", topic="进阶", stage="二", prerequisites=["a"], urls=["https://a.example", "https://b.example"]),
]


def article(node, day="2026-12-01", **extra):
    return dict(node_id=node, topic={"a": "基础", "b": "进阶"}.get(node, node), date=day, **extra)


def feedback(difficulty="偏难", correct=1, **extra):
    return dict(node_id="a", date="2026-12-02", difficulty=difficulty, correct=correct, **extra)


class PlannerTests(unittest.TestCase):
    def test_dependency_and_exposure(self):
        self.assertEqual(planner.choose(NODES, [], [], "2026-12-02")["node_id"], "a")
        plan = planner.choose(NODES, [article("a")], [], "2026-12-02")
        self.assertEqual(plan["node_id"], "b")

    def test_remedial_then_block(self):
        records = [article("a")]
        plan = planner.choose(NODES, records, [feedback()], "2026-12-02")
        self.assertEqual(plan["review_kind"], "remedial")
        records.append(article("a", "2026-12-02", review_kind="remedial", feedback_date="2026-12-02"))
        with self.assertRaisesRegex(ValueError, "没有可推进"):
            planner.choose(NODES, records, [feedback()], "2026-12-03")
        self.assertEqual(planner.choose(NODES, records, [feedback("适中", 3)], "2026-12-03")["node_id"], "b")

    def test_interval_and_weekly(self):
        self.assertEqual(planner.choose(NODES, [article("a")], [], "2026-12-15")["review_kind"], "interval")
        records = [dict(topic=str(i), date=f"2026-12-{i+1:02}") for i in range(6)]
        self.assertEqual(planner.choose(NODES, records, [], "2026-12-07")["review_kind"], "weekly")

    def test_no_future_feedback(self):
        self.assertEqual(planner.choose(NODES, [article("a")], [feedback()], "2026-12-01")["node_id"], "b")

    def test_feedback_validation(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "feedback.json"
            p.write_text(json.dumps([feedback("适中", 4)]))
            with self.assertRaises(ValueError):
                planner.load_feedback(p)
            p.write_text(json.dumps([feedback("适中", 3, mastery="基本掌握")]))
            self.assertEqual(planner.load_feedback(p)[0]["correct"], 3)

    def test_real_path_integrity(self):
        path = Path(__file__).resolve().parents[1] / "learning-path.json"
        nodes = json.loads(path.read_text())
        seen = set()
        for n in nodes:
            self.assertTrue(set(n["prerequisites"]) <= seen)
            self.assertGreaterEqual(len(set(n["urls"])), 2)
            seen.add(n["id"])


if __name__ == "__main__":
    unittest.main()
