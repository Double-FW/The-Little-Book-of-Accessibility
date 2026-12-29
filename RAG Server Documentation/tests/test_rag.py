import sys,json,unittest,copy
from pathlib import Path
P=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(P))
import build_reference as b
import chunk_sources as c
import eval_retrieval as e
class Checks(unittest.TestCase):
 def setUp(self):
  self.inv=json.loads((P/'Source_Inventory.json').read_text())
  self.chunks=e.load_chunks(P/'chunk_manifest.json')
  self.texts={x['chunk_id']:e.norm(x['text']) for x in self.chunks}
 def test_integrity(self):
  self.assertEqual(b.build(self.inv['source_revision']),self.inv)
  self.assertTrue(b.freshness('HEAD'))
  self.assertEqual(len(self.chunks),len({x['chunk_id'] for x in self.chunks}))
  cache={}
  for x in self.chunks:
   key=x["source_path"]
   if key not in cache:cache[key]=b.git('show',x['source_revision']+':'+x['source_path']).decode().splitlines()
   raw=cache[key]
   self.assertEqual(x['text'],'\n'.join(raw[x['line_start']-1:x['line_end']]))
   self.assertEqual(x['selection_role'],'review_only')
 def test_corrupt_provenance(self):
  inv=copy.deepcopy(self.inv);inv['sources'][0]['git_blob']='bad'
  with self.assertRaises(SystemExit):c.build(b.ROOT,inv,400,3200)
 def test_duplicate_source(self):
  inv=copy.deepcopy(self.inv);inv['sources'].append(inv['sources'][0]);inv['source_count']+=1
  with self.assertRaises(SystemExit):c.build(b.ROOT,inv,400,3200)
 def test_metadata(self):
  with self.assertRaises(ValueError):c.split_frontmatter(['---','status: draft'])
 def test_routes(self):
  routes=json.loads((P/'task_routing.json').read_text());known={s['id']:s['path'] for s in self.inv['sources']}
  self.assertTrue(routes)
  for row in routes:
   self.assertFalse(row['unresolved_paths'])
   for s in row['start_with']:self.assertEqual(known[s['source_id']],s['path'])
 def test_anchors(self):
  for file in ['eval_questions.json','eval_holdback.json']:
   qs=json.loads((P/file).read_text())['questions'];self.assertEqual(e.validate(qs,self.chunks,self.texts),[])
  bad=copy.deepcopy(qs[0]);bad['evidence'][0]['phrase']='missing-unique-evidence-zz'
  self.assertTrue(e.validate([bad],self.chunks,self.texts))
  with self.assertRaises(ValueError):e.score(qs,self.chunks,self.texts,lambda q,k:['not-a-chunk'],[5])
 def test_instruction_dependency_boundary(self):
  ids={s["id"] for s in self.inv["sources"]}
  self.assertEqual(ids,{f"S{i:03}" for i in range(2,20)} - {"S004"} | {"S021","S022","S023","S024","S025","S026","S027","S028","S029","S030","S031"})
  self.assertFalse(any(x["source_id"]=="S004" for x in self.chunks))
  self.assertIn("AGENTS.md",self.inv["dependency_blobs"])
  self.assertIn("The_Little_Book_of_Accessibility_Skill-Instruction.md",self.inv["dependency_blobs"])
  self.assertTrue(any(x["source_id"]=="S017" for x in self.chunks))
  self.assertFalse(any(x["source_id"] in {"S001","S020"} for x in self.chunks))
 def test_new_guides(self):
  cases = [
   ("S021", "programme management prioritise consequence evidence procurement"),
   ("S022", "inclusive customer experiences lifecycle emotional functional POUR satisfaction"),
   ("S023", "accessibility regulation compliance evidence legal jurisdiction applicable requirements"),
   ("S024", "accessibility assurance four technical assessment layers automated keyboard manual assistive technology"),
   ("S025", "inclusive research participation co-design meaningful influence recruit design alternatives"),
   ("S026", "disability data measurement evidence demographic audience estimates denominator overlap"),
   ("S027", "accessible inclusive brand experiences brand promise emotional expression brand design systems"),
   ("S028", "AI mediated accessibility agentic experiences LGIR delegation bounded authority recoverable action"),
   ("S029", "accessibility cultural participation social currency games media shared experiences contribution"),
   ("S030", "inclusive organisational corporate communications documents email events video production handoff"),
   ("S031", "corporate reporting SWOT balanced scorecard McKinsey 7S Ansoff GE nine box governance"),
   ("S031", "GE McKinsey nine box discretionary portfolio attractiveness business strength low rating access"),
   ("S031", "Ansoff market penetration product development market development diversification accessibility growth"),
   ("S008", "language disability and otherness ordinary audience disabled people identity terms organisational language"),
   ("S015", "structured content and machine interoperability semantics content provenance reuse authority structured data"),


  ]
  retriever=e.BM25(self.chunks)
  by_id={c["chunk_id"]:c["source_id"] for c in self.chunks}
  chunks_by_id={c["chunk_id"]:c for c in self.chunks}
  expected_sections={"S008":"Language, disability and otherness","S015":"Structured content and machine interoperability"}
  for sid, query in cases:
   with self.subTest(source=sid):
    hits=retriever.retrieve(query, 5)
    self.assertIn(sid, [by_id[cid] for cid in hits])
    if sid in expected_sections:
     self.assertTrue(any(by_id[cid]==sid and expected_sections[sid] in chunks_by_id[cid]["heading_path"] for cid in hits))
    source=next(x for x in self.inv["sources"] if x["id"]==sid)
    config=json.loads((P.parent/"huggingface/export-config.json").read_text())
    self.assertIn(source["path"], config["files"])
 def test_mobile_record_ids(self):
  import eval_v2 as v
  mobile=[x for x in self.chunks if x["source_id"]=="S014" and x["canonical_record_id"]]
  ids={x["canonical_record_id"] for x in mobile}
  self.assertTrue({f"DFW-LBA-MOB-{n:03d}" for n in range(1,50)} <= ids)
  self.assertTrue(all(x["canonical_record_id"] in x["owned_record_ids"] and x["canonical_record_id"] in x["search_text"] for x in mobile))
  by_id={x["chunk_id"]:x for x in self.chunks}
  retriever=v.FieldedLexical(self.chunks)
  for identifier in sorted(ids):
   with self.subTest(identifier=identifier):
    hit=retriever.retrieve(identifier,1)[0]
    self.assertEqual(by_id[hit]["canonical_record_id"],identifier)
    self.assertEqual(by_id[hit]["source_id"],"S014")
 def test_invalid_schema(self):
  bad=copy.deepcopy(self.chunks);bad[0]["source_revision"]="wrong"
  with self.assertRaises(ValueError):c.validate_records(bad,self.inv)
 def test_duplicate_chunk(self):
  self.assertTrue(e.validate([],self.chunks+[self.chunks[0]],self.texts))
if __name__=='__main__':unittest.main()
