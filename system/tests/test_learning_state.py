import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import run as pipeline


class LearningStateTests(unittest.TestCase):
    def test_feedback_sync_is_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            system = root / "system"
            system.mkdir()
            (system / "learning-path.json").write_text(json.dumps([
                dict(id="a", topic="基础", stage="一", prerequisites=[], urls=["https://a.example", "https://b.example"])
            ]))
            (system / "feedback.json").write_text(json.dumps([
                dict(node_id="a", date="2026-12-26", difficulty="适中", correct=3, mastery="基本掌握")
            ], ensure_ascii=False))
            base = root / "学习"
            base.mkdir()
            (base / "knowledge-map.md").write_text("# 知识地图\n\n人工备注\n")
            with patch.object(pipeline, "SYSTEM", system):
                pipeline.sync_learning_state(base, "2026-12-26")
                before = [(base / n).read_text() for n in ("learning-log.md", "knowledge-map.md")]
                pipeline.sync_learning_state(base, "2026-12-26")
                after = [(base / n).read_text() for n in ("learning-log.md", "knowledge-map.md")]
            self.assertEqual(before, after)
            self.assertIn("基本掌握", after[1])
            self.assertIn("人工备注", after[1])
            self.assertEqual(after[0].count("<!-- feedback:"), 1)


if __name__ == "__main__":
    unittest.main()
