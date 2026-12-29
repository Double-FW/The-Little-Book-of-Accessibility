"""The canonical document and the human-readable reference index agree."""
import re
import unittest
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
GUIDE = "Knowledge Base Documents/Mobile First Accessibility UX Design Requirements and Testing Approaches.md"

class MobileGuidelineIDs(unittest.TestCase):
    def test_canonical_ids_and_index(self):
        guide = (ROOT / GUIDE).read_text()
        index = (ROOT / "Mobile_Guideline_Index.md").read_text()
        rows = re.findall(
            r'^<a name="(dfw-lba-mob-\d{3,})"></a>\n\n### ([^\n]+)\n\n\*\*Guideline ID:\*\* (DFW-LBA-MOB-\d{3,})$',
            guide, re.M)
        self.assertEqual(len(rows), len(re.findall(r'^### ', guide, re.M)))
        self.assertEqual(len(rows), len(set(row[2] for row in rows)))
        self.assertEqual(len(rows), len(set(row[0] for row in rows)))
        self.assertTrue({f"DFW-LBA-MOB-{n:03d}" for n in range(1, 50)} <= {row[2] for row in rows})
        for anchor, title, identifier in rows:
            self.assertEqual(anchor, identifier.lower())
        entries = re.findall(r'^\| \[(DFW-LBA-MOB-\d{3,})\]\(([^#]+)#([^)]*)\) \| ([^|]+) \|$', index, re.M)
        self.assertEqual(len(entries), len(rows))
        self.assertEqual({(anchor, title, identifier) for anchor, title, identifier in rows},
                         {(anchor, title, identifier) for identifier, path, anchor, title in entries})
        self.assertTrue(all(unquote(path) == GUIDE for _, path, _, _ in entries))

    def test_guideline_layout(self):
        guide = (ROOT / GUIDE).read_text()
        for section in re.split(r'^### ', guide, flags=re.M)[1:]:
            for label in ("Requirement", "Approach", "Testing Procedure", "Outcome", "Supporting guidance", "Related QA evidence"):
                self.assertIn(f"**{label}**", section)

if __name__ == "__main__":
    unittest.main()
