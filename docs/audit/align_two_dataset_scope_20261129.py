"""Editorial alignment with the user's two-paper/two-dataset requirement."""
from pathlib import Path
import hashlib
import json
import nbformat

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'artifacts/two_dataset_final_20261129'
OUT.mkdir(exist_ok=True)
generated = ROOT / 'manuscript/corrected/generated'
before = {str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
          for p in generated.iterdir() if p.is_file()}
(OUT / 'generated_before.json').write_text(json.dumps(before, indent=2), encoding='utf-8')

def edit(rel, old, new):
    p = ROOT / rel
    t = p.read_text(encoding='utf-8')
    if old not in t:
        raise RuntimeError(f'Missing anchor in {rel}: {old[:70]}')
    p.write_text(t.replace(old, new), encoding='utf-8')

# Record the clarified requirement, without rewriting historical decisions.
p = ROOT / 'docs/decisions.md'
with p.open('a', encoding='utf-8') as f:
    f.write('\n| D-44 | Pengguna menegaskan ulang 29 November 2026: ketentuan tugas berubah menjadi dua paper utama dan dua dataset saja, EBBU-2017/HP. Penambahan sepuluh paper dan dataset ketiga tidak diperlukan. | Klarifikasi langsung pengguna pada percakapan ini, menguatkan D-26 dan ruang lingkup awal. | Hentikan perluasan literatur; dua paper utama tetap R15/R2, referensi pendukung tetap ada. Pertegas baseline dan interpretasi hasil tersimpan tanpa eksperimen baru. Generalisasi di luar dua koleksi tetap tidak diklaim; future work difokuskan pada analisis dalam lingkup dua dataset. Tidak mengubah freeze/config/split/bundle atau angka generator; tidak membaca label individual TEST. |\n')

edit('docs/PRD.md', '## 1 Keputusan dan tujuan', '''Klarifikasi terbaru 29 November 2026 (D-44): tugas memakai **dua paper utama dan
dua dataset saja (EBBU-2017 dan HP)**. Tidak ada kewajiban sepuluh paper atau
penambahan dataset ketiga. Referensi pendukung tidak dihitung sebagai paper utama
tambahan. Batas generalisasi di luar kedua koleksi tetap dinyatakan sebagai
keterbatasan bukti, bukan kekurangan jumlah dataset untuk pengumpulan.

## 1 Keputusan dan tujuan''')
edit('README.md', '**Project category:**', '**Lingkup tugas final:** dua paper utama (Sánchez-Paniagua 2022 dan Rashid 2024) serta dua dataset (EBBU-2017 dan HISPAR–Phishstats/HP). Tidak diperlukan perluasan menjadi sepuluh paper atau penambahan dataset ketiga (D-44).\n\n**Project category:**')
edit('docs/project_positioning.md', '# Posisi proyek dan kesesuaian tugas', '''# Posisi proyek dan kesesuaian tugas

**Acuan terbaru 29 November 2026 (D-44): dua paper utama dan dua dataset saja.**
Paper utama R15/R2 dan dataset EBBU-2017/HP sudah memenuhi ketentuan jumlah.
Sepuluh paper dan dataset ketiga tidak menjadi syarat pengumpulan. Referensi
pendukung tetap dipakai sesuai relevansi. Batas klaim di luar kedua koleksi
tetap berlaku; tidak ada penambahan eksperimen hanya untuk mengejar jumlah.
Catatan jumlah halaman/status pada bagian historis di bawah mengikuti siklus
lama; berkas final aktif ditunjuk oleh README.''')

base = 'manuscript/corrected/sections/'
edit(base+'methods.tex', '\\subsection{Source-only feature selection}', '''\\subsection{Source-only feature selection}
\\textit{Baseline roles.} ALL (37 features) is the direct baseline for whether feature selection helps; MEAN-PI at matched $k$ controls whether stability ranking helps at the same budget. The exploratory LogReg and HTTPS-rule baselines below use FIT/VAL and are reported separately from frozen TEST results.
''')
edit(base+'results.tex', 'A VAL FPR constraint therefore does not guarantee the same operating point on either TEST population.', r'''A VAL FPR constraint therefore does not guarantee the same operating point on either TEST population. For RF ALL in EBBU$\rightarrow$HP, that low-FPR source threshold recalls only \res{RecABRFALL} of target phishing despite F1 \res{F1ABRFALL} at the separate F1-max threshold. These are different operating points, not contradictory scores.''')
edit(base+'discussion.tex', '\\textit{Value of source-domain stability.}', r'''\textit{What the evaluation weights change.} For EBBU-trained LightGBM ALL, URL-weighted F1 rises from \res{F1AALGBMALL} internally to \res{F1ABLGBMALL} on HP, whereas domain-balanced F1 falls from \res{F1dbAALGBMALL} to \res{F1dbABLGBMALL}. Domain-balanced weights assign each URL the inverse of its domain's cohort size, giving domains equal total weight before computing F1; this is not the mean of per-domain F1. The apparent transfer gain therefore depends on the estimand: frequent domains contribute more to the URL-weighted result. Neither weighting isolates a causal source effect. The low-FPR RF example in RQ1 also shows why an F1-max result alone cannot choose a blocking threshold.

\textit{Value of source-domain stability.}''')
edit(base+'discussion.tex', 'Selection used labelled FIT of both collections, so evidence of transfer to an entirely unseen collection requires a third source.', 'Selection used labelled FIT of both collections; the reported evidence concerns held-out domains within these two collections and makes no claim about an entirely unseen collection.')
edit(base+'discussion.tex', '(iii) budget for a third source from the start, so that selection evidence and evaluation come from different collections;', '(iii) plan repeated domain-group development splits within EBBU/HP to assess split sensitivity without reopening frozen TEST;')
(ROOT/base/'future.tex').write_text(r'''\section{Future Work}
Further work can remain within the two-dataset scope. \emph{(i) Split sensitivity.} Repeat domain-group FIT/VAL partitions of EBBU and HP under a separately specified exploratory protocol, retaining the original frozen TEST and avoiding its reuse for model choice. \emph{(ii) Conditional direction.} Compare the marginal ranking gate with conditional diagnostics or softer penalties; F23 re-enters the current final prefix, and its isolated effect has not been established. \emph{(iii) Threshold transfer.} Compare locked source thresholds with label-free recalibration from target score distributions under declared access constraints, keeping ranking and operating-point effects separate. \emph{(iv) Cost and weighting.} Profile parsing, extraction and inference separately and report URL-weighted alongside domain-balanced outcomes. These are proposed studies, not additional results of this project. Conclusions remain limited to EBBU/HP; neither dataset acquisition nor a third dataset is needed to complete the present assignment.
''', encoding='utf-8')
# Keep scientific limits without making an extra dataset a task requirement.
for rel in [base+'abstract.tex', base+'introduction.tex', base+'methods.tex']:
    p=ROOT/rel; t=p.read_text(encoding='utf-8')
    t=t.replace('it does not test an unseen third collection', 'its evidence is restricted to held-out domains of these two collections')
    t=t.replace('not an unseen third collection', 'with conclusions restricted to those two collections')
    p.write_text(t, encoding='utf-8')

edit('slides/slides.tex', 'plan a third source;', 'plan repeated FIT/VAL domain-group splits within EBBU/HP;')
edit('slides/slides.tex', r'\item \key{Third source}: select on two collections, evaluate on an untouched third one (new protocol + holdout).', r'\item \key{Split sensitivity}: repeated domain-group FIT/VAL splits within EBBU/HP; keep frozen TEST out of model choice.')
edit('slides/slides.tex', 'validation on an untouched third collection is needed.', 'claims remain restricted to EBBU/HP.')
edit('slides/slides.tex', r'\item \key{Contemporary, temporal data}: does HTTPS still separate the classes in recent feeds?', r'\item \key{Evaluation weights}: compare URL-weighted and domain-balanced results; assess operating thresholds separately.')
# Add interpretation to an existing frame; no additional presentation frame.
p=ROOT/'slides/slides.tex'; t=p.read_text(encoding='utf-8')
anchor=r'\begin{frame}{RQ1: transfer is asymmetric}'
if anchor not in t:
    anchor=r'\begin{frame}{RQ1: transfer is asymmetric}'  # fail explicitly below
if anchor not in t:
    raise RuntimeError('RQ1 slide anchor missing')
a=t.index(anchor); b=t.index('\\end{frame}',a)
t=t[:b]+r'''\vspace{1mm}
\small Domain-balanced LightGBM ALL F1: \res{F1dbAALGBMALL}$\rightarrow$\res{F1dbABLGBMALL}, despite the URL-weighted gain.\\
RF ALL at the source low-FPR threshold recalls only \res{RecABRFALL} of target phishing; F1-max uses another threshold.
'''+t[b:]
p.write_text(t, encoding='utf-8')

p=ROOT/'docs/defense_qa.md'; t=p.read_text(encoding='utf-8')
t=t.replace('sumber ketiga (Future Work i).', 'evaluasi yang tidak diwakili dua koleksi ini; proyek saat ini tidak mengklaim generalisasi tersebut dan tidak membutuhkan dataset tambahan untuk tugas.')
t=t.replace('- Sumber ketiga direncanakan sejak awal.', '- Rencanakan repeated domain-group FIT/VAL splits di EBBU/HP; TEST beku tidak dipakai memilih metode.')
t=t.replace('1. Seleksi berbasis stabilitas **lintas sumber**, diuji di sumber ketiga.', '1. Uji sensitivitas split dan perbandingan selektor pada budget sama dalam FIT/VAL EBBU/HP.')
t='''# Acuan pengumpulan terbaru — 29 November 2026

Ketentuan final: **dua paper utama dan dua dataset (EBBU-2017/HP)**. Tidak perlu
sepuluh paper atau dataset ketiga. Referensi tambahan adalah pendukung, bukan
paper utama tambahan. Tidak menguji koleksi di luar EBBU/HP merupakan batas
klaim, bukan kegagalan memenuhi jumlah dataset.

'''+t
t+='''\n\n## Dua contoh interpretasi untuk presentasi\n\n- URL-weighted F1 LightGBM ALL EBBU→HP naik 0,902→0,922, sedangkan domain-balanced F1 turun 0,872→0,796 (semua dari macro hasil tersimpan). Pembobotan domain memberi bobot total sama pada tiap domain; ini bukan rata-rata F1 per domain. Jadi kesimpulan transfer bergantung pada unit pembobotan.\n- RF ALL EBBU→HP memiliki recall 0,017 pada threshold yang dibatasi FPR source VAL ≤1%. F1 0,917 memakai threshold F1-max yang berbeda. Jangan memakai skor F1-max untuk menjanjikan recall pada operating point lain.\n'''
p.write_text(t, encoding='utf-8')

p=ROOT/'notebooks/phishing_research_pipeline.ipynb'; nb=nbformat.read(p,4)
for c in nb.cells:
    if c.cell_type!='markdown': continue
    c.source=c.source.replace('plan a third source','plan repeated domain-group FIT/VAL splits within EBBU/HP')
    c.source=c.source.replace('A third unseen collection remains untested.', 'Conclusions remain limited to the two observed collections; no additional dataset is required for this assignment.')
    if c.source.startswith('# DA-GAFS'):
        c.source+='''\n\n**Current assignment requirement (user clarification, D-44): two primary papers and exactly two datasets, EBBU-2017 and HP.** The earlier ten-paper requirement is superseded; supporting citations remain relevant. No third dataset is required or added. ALL is the full-feature baseline; MEAN-PI at matched k controls the ranking comparison. RQ5/LogReg/HTTPS diagnostics and DA-GAFS use FIT/VAL and remain exploratory.'''
nbformat.write(nb,p)
assert before=={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
               for p in generated.iterdir() if p.is_file()}
print('Two-paper/two-dataset alignment complete; all generated files unchanged.')
