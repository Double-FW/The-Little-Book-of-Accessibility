"""Verify canonical identity, pinned constitutional manifest and selection boundaries."""
import hashlib
import json
import re
import unittest
from pathlib import Path
from urllib.parse import quote

import yaml
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/Double-FW/The-Little-Book-of-Accessibility/blob/main/"
class Phase5Identity(unittest.TestCase):
    def test_constitution_manifest(self):
        manifest = yaml.safe_load((ROOT / 'repository.yaml').read_text())
        schema_bytes = (ROOT / 'governance/repository.schema.json').read_bytes()
        self.assertEqual(hashlib.sha256(schema_bytes).hexdigest(), 'd74ed1d56941993bf34d73a1b8dd647803b7f8a0077fcaac21709a8807bee495')
        Draft202012Validator(json.loads(schema_bytes)).validate(manifest)
        self.assertEqual(manifest['repository']['authority_level'], 'guidance')
        self.assertEqual(manifest['repository']['authority_sources'][0]['revision'], '7aab575f9d2b577ebe9d338bfee5d3fbadd193a5')
        self.assertEqual(manifest['repository']['ontology_version'], '3.0.0')
        self.assertEqual(manifest['repository']['principle_registry_version'], '1.0.0')
    def test_source_register_and_metadata(self):
        r = json.loads((ROOT/'Knowledge_Source_Register.json').read_text())['documents']
        config = json.loads((ROOT/'RAG Server Documentation/source_selection.json').read_text())
        hf = json.loads((ROOT/'huggingface/export-config.json').read_text())
        by_path = {x['path']: x for x in r}
        self.assertEqual(len(by_path),len(r))
        self.assertEqual(len({x['document_id'] for x in r}),len(r))
        for row in r:
            with self.subTest(path=row['path']):
                text = (ROOT/row['path']).read_text()
                md = yaml.safe_load(text.split('---',2)[1])
                self.assertEqual(md['document_id'], row['document_id'])
                self.assertEqual(md['canonical_path'], row['path'])
                self.assertEqual(md['canonical_url'], BASE+quote(row['path']))
                self.assertEqual(md['canonical_url'],row['canonical_url'])
                self.assertIn(row['path'],hf['files'])
                if row['rag_source_id']:
                    self.assertEqual(md['rag_source_id'],row['rag_source_id'])
                    self.assertEqual(row['document_id'],'DFW-LBA-DOC-'+row['rag_source_id'][1:])
        for source in config['sources']:
            row=by_path[source['path']]
            self.assertEqual(source['document_id'],row['document_id'])
            self.assertEqual(source['canonical_url'],row['canonical_url'])
            self.assertEqual(source['id'],row['rag_source_id'])
        self.assertEqual({x['id'] for x in config['sources']},{x['rag_source_id'] for x in r if x['rag_source_id']})
        self.assertTrue(set(hf['default_excluded_paths']).isdisjoint(x['path'] for x in config['sources']))
if __name__ == '__main__':
    unittest.main()
