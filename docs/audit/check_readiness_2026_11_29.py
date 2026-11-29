"""Read-only artifact checks; never deserialize individual TEST labels."""
from pathlib import Path
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'src'))
import nbformat
import pymupdf
from PIL import Image, ImageDraw
from phishresearch.freeze import verify_freeze

OUT = ROOT / 'artifacts/submission_review_20261129'
OUT.mkdir(exist_ok=True)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

frozen = verify_freeze(ROOT / 'artifacts/freeze.json', ROOT)
baseline = json.loads((ROOT / 'artifacts/publication_audit/baseline.json').read_text())
protected = {p: digest(ROOT / p) == h for p, h in baseline['protected_sha256'].items()}
nbpath = ROOT / 'notebooks/phishing_research_pipeline.ipynb'
nb = nbformat.read(nbpath, as_version=4)
nbformat.validate(nb)
code = [c for c in nb.cells if c.cell_type == 'code']
execution = json.loads((ROOT / 'artifacts/notebook_audit/execution.json').read_text())
result = {'review_date': '2026-11-29', 'freeze_hash': frozen['freeze_hash'],
          'freeze_files_verified': len(frozen['body']['file_hashes']),
          'protected_outputs_checked': len(protected), 'protected_outputs_unchanged': all(protected.values()),
          'test_labels_deserialized': False, 'dataset_urls_opened': False,
          'notebook': {'code_cells': len(code), 'executed_cells': sum(c.execution_count is not None for c in code),
                       'error_outputs': sum(o.output_type == 'error' for c in code for o in c.outputs),
                       'execution_evidence_hash_matches': digest(nbpath) == execution['notebook_sha256']}, 'pdf': {}}
for name, rel, cols in [('paper', 'manuscript/corrected/main.pdf', 2), ('slides', 'slides/slides.pdf', 3)]:
    pdf_bytes = (ROOT / rel).read_bytes()
    (OUT / f'{name}_reviewed_snapshot.pdf').write_bytes(pdf_bytes)
    doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    texts = [p.get_text() for p in doc]
    thumbs = []
    for i, page in enumerate(doc):
        pix = page.get_pixmap(matrix=pymupdf.Matrix(1.3, 1.3), alpha=False)
        pix.save(OUT / f'{name}_{i+1:02}.png')
        thumb = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
        thumb.thumbnail((420, 550))
        thumbs.append(thumb)
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new('RGB', (cols * 440, rows * 580), 'white')
    draw = ImageDraw.Draw(sheet)
    for i, thumb in enumerate(thumbs):
        x, y = (i % cols) * 440, (i // cols) * 580
        draw.text((x + 8, y + 5), f'{name} {i+1}', fill='black')
        sheet.paste(thumb, (x + 8, y + 25))
    sheet.save(OUT / f'{name}_overview.png')
    result['pdf'][name] = {'pages': len(doc), 'sha256': hashlib.sha256(pdf_bytes).hexdigest(),
                           'unresolved_question_marks': any('??' in t for t in texts),
                           'placeholder_pages': [i+1 for i,t in enumerate(texts) if 'TEAM MEMBER 1' in t or 'member 1 e-mail' in t],
                           'reference_pages': [i+1 for i,t in enumerate(texts) if 'REFERENCES' in t]}
base = ROOT / 'manuscript/corrected'
macros = '\n'.join((base / 'generated' / f).read_text() for f in ['macros.tex','ext_macros.tex','dagafs_macros.tex'])
defined = set(re.findall(r'\{r@([^}]+)\}', macros))
sources = '\n'.join(p.read_text() for p in (base / 'sections').glob('*.tex'))
used = set(re.findall(r'\\res\{([^}]+)\}', sources))
result['unresolved_active_result_macros'] = sorted(used - defined)
result['paper_log_overfull'] = (base / 'main.log').read_text().count('Overfull')
result['slides_log_overfull'] = (ROOT / 'slides/slides.log').read_text().count('Overfull') if (ROOT / 'slides/slides.log').exists() else None
(OUT / 'checks.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
print(json.dumps(result, indent=2))
