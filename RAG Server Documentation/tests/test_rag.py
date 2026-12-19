import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / (name + ".py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

chunk = module("chunk_sources")
evalmod = module("eval_retrieval")

class TestRag(unittest.TestCase):
    def test_metadata(self):
        meta, start = chunk.split_frontmatter(["---", "review:", "  approval_status: pending", "flag: false", "---", "# Content"])
        self.assertEqual(start, 5)
        self.assertEqual(chunk.flatten(meta), {"review.approval_status": "pending", "flag": False})

    def test_bad_metadata(self):
        with self.assertRaises(ValueError):
            chunk.split_frontmatter(["---", "status: draft"])

    def test_routing(self):
        rows = chunk.parse_routing("## Task-based source routing\n| Task | Start with |\n| --- | --- |\n| Example | [Missing](missing.md) |", {})
        self.assertEqual(rows[0]["unresolved_paths"], ["missing.md"])

    def test_corpus_and_anchors(self):
        chunks = evalmod.load_chunks(ROOT / "chunks.jsonl")
        texts = {c["chunk_id"]: evalmod.norm(c["text"]) for c in chunks}
        for name in ("eval_questions.json", "eval_holdback.json"):
            questions = json.loads((ROOT / name).read_text())["questions"]
            self.assertEqual(evalmod.validate(questions, chunks, texts), [])
        q = {"id":"bad", "category":"fact", "behaviour":{"must":["x"]}, "evidence":[]}
        self.assertTrue(evalmod.validate([q], chunks, texts))
        with self.assertRaises(ValueError):
            evalmod.score([{"id":"bad","category":"fact","question":"test","evidence":[]}], chunks, texts, lambda q,k:["not-a-chunk"], [5])

    def test_chunk_exact_spans(self):
        source = {"id":"S000","path":"sample.md","git_blob":"abcdef"}
        raw = "# Sample\n\n## Section\n\nA qualification.\n\nSecond paragraph.\n"
        chunks, _, start, lines = chunk.chunk_source(source, raw, "rev", "owner/repo", "MIT", 10, 35)
        chunk.verify_coverage(source, chunks, start, lines)
        self.assertTrue(all(c["status"] == "unknown" for c in chunks))
        self.assertTrue(all(c["source_revision"] == "rev" for c in chunks))

if __name__ == "__main__":
    unittest.main()
