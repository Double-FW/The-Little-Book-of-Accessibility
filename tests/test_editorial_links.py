"""Check relative Markdown references across the source and governance documents.

This deliberately does not fetch external URLs or assess their relevance.
"""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCES = sorted((ROOT / "Knowledge Base Documents").iterdir()) + [
    ROOT / name for name in (
        "README.md", "AGENTS.md", "Editorial_Consistency_Review.md", "Evidence_Review.md", "Mobile_Guideline_Index.md", "Guideline_Identifier_Convention.md", "NOTICE.md", "CHANGELOG.md", "Phase_5_Integration_Review.md",
        "The_Little_Book_Of_Accessibility_Thinking.md",
        "The_Little_Book_of_Accessibility_Skill-Instruction.md",
        "Little_Book_Organisational_Agent_and_Workflow_Governance_Map.md",
    )
]


def heading_anchors(text):
    seen = {}
    anchors = set()
    for heading in re.findall(r"^#{1,6} (.+)$", text, re.M):
        slug = re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")
        count = seen.get(slug, 0)
        anchors.add(f"{slug}-{count}" if count else slug)
        seen[slug] = count + 1
    anchors.update(re.findall(r'<a (?:name|id)="([^"]+)"></a>', text))
    return anchors


class EditorialLinksTests(unittest.TestCase):
    def test_relative_paths_and_markdown_anchors(self):
        for source in SOURCES:
            if not source.is_file():
                continue
            for link in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
                url = urlsplit(link)
                if url.scheme or url.netloc:
                    continue
                with self.subTest(source=source.name, link=link):
                    target = source.parent / unquote(url.path) if url.path else source
                    self.assertTrue(target.exists(), f"Missing target: {target}")
                    if url.fragment and target.suffix == ".md" and target.is_file():
                        self.assertIn(unquote(url.fragment), heading_anchors(target.read_text(encoding="utf-8")))
