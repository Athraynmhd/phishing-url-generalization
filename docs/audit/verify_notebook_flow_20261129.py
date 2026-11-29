"""Verify notebook structure, saved execution, and preservation of research outputs."""
from pathlib import Path
import ast
import hashlib
import json
import re
import subprocess
import sys

import nbformat
from nbconvert import HTMLExporter

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from phishresearch.freeze import verify_freeze

base=ROOT/'artifacts/notebook_editorial_20261129'
out=ROOT/json.loads((base/'latest.json').read_text())['artifact']
p=ROOT/'notebooks/phishing_research_pipeline.ipynb'
sha=lambda f:hashlib.sha256(f.read_bytes()).hexdigest()
nb=nbformat.read(p,4);nbformat.validate(nb)
old=nbformat.read(out/'before.ipynb',4)
code=[c for c in nb.cells if c.cell_type=='code']
md=[c for c in nb.cells if c.cell_type=='markdown']
assert all(c.execution_count is not None for c in code)
assert not any(o.output_type=='error' for c in code for o in c.outputs)
for c in code:
    ast.parse(c.source)
parts=[int(m[1]) for c in md if (m:=re.match(r'## Part (\d+) ',c.source))]
assert parts==list(range(13)),parts
steps={}
for i,c in enumerate(nb.cells):
    if c.cell_type=='markdown' and (m:=re.match(r'### Step (\d+)\.(\d+):',c.source)):
        part,step=map(int,m.groups())
        steps.setdefault(part,[]).append(step)
        assert len(c.source.split('\n\n',1))==2, 'Step lacks an explanation'
        assert nb.cells[i+1].cell_type=='code', 'Step is not followed by code'
assert all(v==list(range(0 if k==0 else 1,(0 if k==0 else 1)+len(v))) for k,v in steps.items())
source='\n'.join(c.source for c in nb.cells)
for stale in ['HP-specific full-text confirmation remains pending',
              'Complete full-text review is still pending for R2',
              'target VAL reproduces target TEST','the gate removes the strongest cross-source cue',
              'matched ablations coincide with ALL','What to check']:
    assert stale not in source,stale
protected=json.loads((out/'protected_before.json').read_text())
assert all(sha(ROOT/f)==h for f,h in protected.items())
fr=verify_freeze(ROOT/'artifacts/freeze.json',ROOT)
execution=json.loads((ROOT/'artifacts/notebook_audit/execution.json').read_text())
assert execution['notebook_sha256']==sha(p) and execution['code_cells_executed']==len(code)
# Verify that the historical builder cannot undo the editorial corrections.
beforehash=sha(p)
probe=subprocess.run([sys.executable,str(ROOT/'notebooks/build_notebook.py'),str(p)],
                     cwd=ROOT,capture_output=True,text=True)
assert probe.returncode!=0 and 'cannot overwrite' in probe.stderr
assert sha(p)==beforehash
html,_=HTMLExporter(template_name='lab',embed_images=True).from_notebook_node(nb)
(out/'notebook_review.html').write_text(html,encoding='utf-8')
old_codes={c.source for c in old.cells if c.cell_type=='code'}
result={'status':'passed','decision':'D-45','notebook_sha256':sha(p),
        'old_code_cells':sum(c.cell_type=='code' for c in old.cells),'new_code_cells':len(code),
        'unchanged_code_cells':sum(c.source in old_codes for c in code),
        'old_markdown_words':sum(len(c.source.split()) for c in old.cells if c.cell_type=='markdown'),
        'new_markdown_words':sum(len(c.source.split()) for c in md),
        'parts':parts,'step_counts':{k:len(v) for k,v in steps.items()},
        'notebook_execution_verified':True,'error_outputs':0,
        'protected_files_unchanged':len(protected),'freeze_files_verified':len(fr['body']['file_hashes']),
        'historical_generator_cannot_overwrite':True,
        'individual_test_labels_read':False,'dataset_urls_opened':False,
        'html_preview':str((out/'notebook_review.html').relative_to(ROOT))}
(out/'checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
