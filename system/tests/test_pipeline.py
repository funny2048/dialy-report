import importlib.util
from pathlib import Path
import tempfile
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
spec = importlib.util.spec_from_file_location("pipeline", Path(__file__).resolve().parents[1] / "run.py")
pipeline = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pipeline)


def candidate(kind="llm"):
    return {"title": "测试", "topic": "缓存", "stage": "第一阶段", "mode": "A",
            "concepts": ["缓存"], "prerequisites": ["请求"],
            "body": "知" * (2100 if kind == "llm" else 1600),
            "sources": [{"author": "机构", "title": "文档", "date": "未知",
                         "url": "https://example.org/a", "supports": "原理"},
                        {"author": "机构", "title": "文档二", "date": "未知",
                         "url": "https://example.org/b", "supports": "实践"}],
            "questions": ["一", "二", "三"], "answers": ["一", "二", "三"]}


class PipelineTests(unittest.TestCase):
    def test_validate(self):
        for kind in ("llm", "cognition"):
            self.assertEqual(len(pipeline.check_candidate(candidate(kind), kind)), 2)

    def test_invalid_length(self):
        c = candidate()
        c["body"] = "短"
        with self.assertRaises(ValueError):
            pipeline.check_candidate(c, "llm")

    def test_duplicate_sources(self):
        c = candidate()
        c["sources"][1]["url"] = c["sources"][0]["url"]
        with self.assertRaises(ValueError):
            pipeline.check_candidate(c, "llm")

    def test_reconcile_idempotent(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            article = base / "每日文章" / "2026-12-26-缓存.md"
            pipeline.atomic(article, pipeline.render(candidate(), "2026-12-26", "llm"))
            pipeline.reconcile(base, article)
            before = [(base / n).read_text() for n in ("learning-log.md", "knowledge-map.md")]
            pipeline.reconcile(base, article)
            self.assertEqual(before, [(base / n).read_text() for n in ("learning-log.md", "knowledge-map.md")])


if __name__ == "__main__":
    unittest.main()
