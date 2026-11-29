"""Verify and render the editorial revision without changing experiment artifacts."""
from pathlib import Path
import hashlib
import json
import re
import sys
import pymupdf
from PIL import Image, ImageDraw

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'))
from phishresearch.freeze import verify_freeze

OUT=ROOT/'artifacts/clarity_revision_20261129'
OUT.mkdir(exist_ok=True)
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
fr=verify_freeze(ROOT/'artifacts/freeze.json',ROOT)
baseline=json.loads((ROOT/'artifacts/publication_audit/baseline.json').read_text())
assert all(sha(ROOT/p)==h for p,h in baseline['protected_sha256'].items())
result={'freeze_valid':True,'freeze_entries':len(fr['body']['file_hashes']),
        'protected_outputs_unchanged':len(baseline['protected_sha256']),
        'individual_test_labels_read':False,'dataset_urls_opened':False,'pdf':{}}
for name,rel,cols in [('paper','manuscript/corrected/main.pdf',2),('slides','slides/slides.pdf',3)]:
    path=ROOT/rel
    d=pymupdf.open(path)
    texts=[p.get_text() for p in d]
    assert not any('??' in t for t in texts)
    log=path.with_suffix('.log').read_text(encoding='utf-8')
    assert not re.search(r'Overfull|undefined|Label\(s\) may have changed',log)
    thumbs=[]
    for i,p in enumerate(d):
        pix=p.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
        pix.save(OUT/f'{name}_{i+1:02}.png')
        im=Image.frombytes('RGB',(pix.width,pix.height),pix.samples)
        im.thumbnail((440,580)); thumbs.append(im)
    sheet=Image.new('RGB',(cols*460,((len(thumbs)+cols-1)//cols)*610),'white')
    draw=ImageDraw.Draw(sheet)
    for i,im in enumerate(thumbs):
        x=(i%cols)*460;y=(i//cols)*610
        draw.text((x+8,y+5),f'{name} {i+1}',fill='black');sheet.paste(im,(x+8,y+24))
    sheet.save(OUT/f'{name}_overview.png')
    result['pdf'][name]={'pages':len(d),'sha256':sha(path),'layout_overflows':0,
                         'unresolved_references':False,'reference_pages':[i+1 for i,t in enumerate(texts) if 'REFERENCES' in t]}
base=ROOT/'manuscript/corrected'
macrofiles=[base/'generated'/f for f in ('macros.tex','ext_macros.tex','dagafs_macros.tex')]
definitions=set(re.findall(r'\{r@([^}]+)\}','\n'.join(p.read_text() for p in macrofiles)))
src='\n'.join(p.read_text() for p in (base/'sections').glob('*.tex'))
assert set(re.findall(r'\\res\{([^}]+)\}',src))<=definitions
result['numeric_file_sha256']={str(p.relative_to(ROOT)):sha(p) for p in (base/'generated').glob('*.tex')}
(OUT/'checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps({k:v for k,v in result.items() if k!='numeric_file_sha256'},indent=2))
