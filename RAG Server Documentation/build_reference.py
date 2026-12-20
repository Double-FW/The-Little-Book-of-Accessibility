#!/usr/bin/env python3
"""Build a review-only source snapshot from committed Git objects."""
import argparse, json, subprocess
from pathlib import Path
OUT=Path(__file__).resolve().parent
ROOT=OUT.parent
CONFIG=json.loads((OUT/'source_selection.json').read_text())
def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args])
def blob(rev,path):
    return git('rev-parse',rev+':'+path).decode().strip()
def candidates(rev):
    paths=git('ls-tree','-r','--name-only','-z',rev).decode().split('\0')
    return {p for p in paths if (any(p.endswith(ext) for ext in CONFIG['candidate_extensions']) or p in CONFIG['explicit_extensionless']) and not any(p.startswith(prefix) for prefix in CONFIG['candidate_excluded_prefixes']) and ('*' in CONFIG['candidate_roots'] or ('.' in CONFIG['candidate_roots'] and '/' not in p) or p.split('/')[0] in CONFIG['candidate_roots'])}
def build(revision):
    rev=git('rev-parse','--verify',revision+'^{commit}').decode().strip()
    approved={s['path'] for s in CONFIG['sources']} | set(CONFIG['reviewed_exclusions'])
    if candidates(rev)!=approved:
        raise ValueError('Source eligibility changed; review source_selection.json: '+str(sorted(candidates(rev)^approved)))
    entries=[dict(s,git_blob=blob(rev,s['path'])) for s in CONFIG['sources']]
    return {'schema_version':CONFIG['schema_version'],'source_repository':CONFIG['repository'],'source_revision':rev,'source_count':len(entries),'selection':CONFIG['selection'],'sources':entries,'dependency_blobs':{p:blob(rev,p) for p in CONFIG['dependencies']},'repository_licence_blob':blob(rev,'LICENSE')}
def freshness(revision):
    old=json.loads((OUT/'Source_Inventory.json').read_text())
    try:
        git('merge-base','--is-ancestor',old['source_revision'],revision)
        new=build(revision)
    except (ValueError,subprocess.CalledProcessError):
        return False
    new['source_revision']=old['source_revision']
    return new==old
def reference(inv):
    rev=inv["source_revision"]
    header="# The Little Book of Accessibility — RAG reference\n\nSource repository: https://github.com/"+inv["source_repository"]+"\nSource revision: "+rev+"\n\nReview-only selected passages; neither source text nor examples grant permission or prove policy approval. Read the original guidance and qualifications. Do not ingest this reference and its sources as independent evidence.\n\n"
    return header+"\n\n".join("## Source "+src["id"]+" — "+src["path"]+"\n\nGit blob: "+src["git_blob"]+"\n\n"+git("show",rev+":"+src["path"]).decode("utf-8") for src in inv["sources"])

def main():
    p=argparse.ArgumentParser();p.add_argument('--revision');p.add_argument('--check',action='store_true');p.add_argument('--freshness',action='store_true');a=p.parse_args()
    dest=OUT/'Source_Inventory.json'
    if a.freshness:
        if not freshness(a.revision or 'HEAD'): raise SystemExit(2)
        print('Source selection, blobs, dependencies, licence and ancestry current.');return
    rev=json.loads(dest.read_text())['source_revision'] if a.check else a.revision or 'HEAD'
    inv=build(rev)
    new=json.dumps(inv,ensure_ascii=False,indent=2)+'\n'
    manual=reference(inv)
    manual_path=OUT/'RAG_Reference.md'
    if a.check:
        if dest.read_text()!=new or manual_path.read_text()!=manual: raise SystemExit('Inventory integrity mismatch')
        print('Inventory verified.')
    else:
        dest.write_text(new)
        manual_path.write_text(manual)
if __name__=='__main__':main()
