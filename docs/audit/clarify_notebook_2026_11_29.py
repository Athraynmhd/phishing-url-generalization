from pathlib import Path
import nbformat

root=Path(__file__).resolve().parents[2]
p=root/'notebooks/phishing_research_pipeline.ipynb'
n=nbformat.read(p,4)
for c in n.cells:
    if c.cell_type!='markdown':
        continue
    c.source=c.source.replace('multi-objective accuracy–cost budget','multi-objective AP–cost budget')
    if c.source.startswith('## Part 1 · Data acquisition'):
        c.source+='''\n\n**Collection provenance is separate from file provenance.** Rashid et al. §4.2 traces EBBU to PhishTank phishing URLs and Yandex search results for benign URLs; the 2022 primary paper did not create EBBU. Rashid et al. compiled HP from HISPAR benign URLs and Phishstats phishing feeds (19 June–26 August 2022, score >5). Exact EBBU collection dates and the HP benign collection date are not established here. Repository commits and manifests identify the reused bytes, not a new collection. No URLs are fetched during extraction. See the manuscript Methods and `docs/literature/r2_fulltext_review.md`.'''
    if c.source.startswith('### RQ6 (exploratory):'):
        c.source+='''\n\n**Interpretation limits.** XS-I uses pooled importance, not the C1 stability term. At matched k=35, XS-I and XS-IS select the same set, so C1's increment is unidentified there. The gate changes ranking and allows F23 back into the final 35-feature subset. Its HP→EBBU matched-budget contrast is negative for RF and positive for LightGBM. The 12-feature XS-I result is post-hoc; comparison with STABLE-PI changes budget and label access. Cost ratios describe parsing+extraction, not end-to-end latency. C5 selects on FIT; VAL compares the selected predictor with the full ensemble, without identifying a causal member effect. A third unseen collection remains untested.'''
    if c.source.startswith('### Step 8.30:'):
        c.source=c.source.replace('Conflicting features drop to the end of the ranking.', 'Conflicts receive zero gated score but remain eligible in long prefixes; ties use the ungated score and feature ID. F23 re-enters the final subset.')
nbformat.write(n,p)
print('Notebook markdown aligned; code cells unchanged.')
