"""Read-only verification of the two-dataset editorial submission revision."""
from pathlib import Path
import hashlib
import json
import re
import sys
import nbformat
import pandas as pd
import pymupdf
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from phishresearch.freeze import verify_freeze

OUT=ROOT/'artifacts/two_dataset_final_20261129'
OUT.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
fr=verify_freeze(ROOT/'artifacts/freeze.json',ROOT)
protected=json.loads((ROOT/'artifacts/publication_audit/baseline.json').read_text())['protected_sha256']
assert all(sha(ROOT/p)==h for p,h in protected.items())
before=json.loads((OUT/'generated_before.json').read_text())
assert all(sha(ROOT/p)==h for p,h in before.items())
pair=json.loads((ROOT/'docs/literature/primary_papers.json').read_text())
assert {p['ref_id'] for p in pair['primary_papers']}=={'R15','R2'}
nbpath=ROOT/'notebooks/phishing_research_pipeline.ipynb'
nb=nbformat.read(nbpath,4);nbformat.validate(nb)
execution=json.loads((ROOT/'artifacts/notebook_audit/execution.json').read_text())
assert execution['notebook_sha256']==sha(nbpath) and execution['error_outputs']==0
result={'decision':'D-44','required_primary_papers':2,'primary_refs':['R15','R2'],
        'datasets':['EBBU-2017','HISPAR-Phishstats/HP'],'new_datasets_added':0,
        'freeze_entries_verified':len(fr['body']['file_hashes']),
        'protected_outputs_unchanged':len(protected),'generated_files_unchanged':len(before),
        'notebook_code_cells_passed':execution['code_cells_executed'],
        'notebook_current_hash_verified':True,'individual_test_labels_read':False,
        'dataset_urls_opened':False,'pdf':{}}
summary=pd.read_csv(ROOT/'artifacts/analysis/summary.csv')
main=summary[(summary.source=='A')&(summary.model=='LGBM')&(summary.config=='ALL')&(summary.policy=='f1_max')]
rf=summary[(summary.source=='A')&(summary.target=='B')&(summary.model=='RF')&(summary.config=='ALL')&(summary.policy=='fpr_le')].iloc[0]
result['saved_aggregate_examples']={'lightgbm_all_A':main[['target','f1_mean','f1_domain_balanced_mean']].to_dict('records'),
                                    'rf_all_A_to_B_fpr_le_recall':float(rf.recall_mean)}
for name,rel,cols in [('paper','manuscript/corrected/main.pdf',2),('slides','slides/slides.pdf',3)]:
    path=ROOT/rel;doc=pymupdf.open(path)
    assert not re.search(r'Overfull|undefined|Label\(s\) may have changed',path.with_suffix('.log').read_text())
    assert not any('??' in p.get_text() for p in doc)
    thumbs=[]
    for i,page in enumerate(doc):
        pix=page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
        pix.save(OUT/f'{name}_{i+1:02}.png')
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        im.thumbnail((440,570));thumbs.append(im)
    sheet=Image.new('RGB',(cols*460,((len(thumbs)+cols-1)//cols)*600),'white')
    draw=ImageDraw.Draw(sheet)
    for i,im in enumerate(thumbs):
        x=(i%cols)*460;y=(i//cols)*600
        draw.text((x+8,y+4),f'{name} {i+1}',fill='black');sheet.paste(im,(x+8,y+23))
    sheet.save(OUT/f'{name}_overview.png')
    refs=[i+1 for i,p in enumerate(doc) if 'REFERENCES' in p.get_text()]
    if name=='paper' and len(doc)>10:
        assert 'REFERENCES' in doc[10].get_text()
        prefix=doc[10].get_text().split('REFERENCES')[0].strip()
        assert prefix=='11', 'Non-reference content spills beyond ten pages'
    result['pdf'][name]={'pages':len(doc),'reference_pages':refs,'sha256':sha(path),'overfull':0,'unresolved':0}
base=ROOT/'manuscript/corrected'
macros='\n'.join((base/'generated'/f).read_text() for f in ['macros.tex','ext_macros.tex','dagafs_macros.tex'])
defs=set(re.findall(r'\{r@([^}]+)\}',macros))
sources='\n'.join(p.read_text() for p in (base/'sections').glob('*.tex'))
assert set(re.findall(r'\\res\{([^}]+)\}',sources))<=defs
(OUT/'checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result,indent=2))
