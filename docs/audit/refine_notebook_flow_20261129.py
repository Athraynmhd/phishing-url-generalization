"""Restructure notebook presentation while preserving frozen research artifacts."""
from pathlib import Path
import datetime as dt
import hashlib
import json
import re
import nbformat

ROOT=Path(__file__).resolve().parents[2]
path=ROOT/'notebooks/phishing_research_pipeline.ipynb'
nb=nbformat.read(path,4)
assert len(nb.cells)==152 and nb.cells[150].source.startswith('def cell(')
stamp=dt.datetime.now(dt.timezone.utc).strftime('%Y%m%dT%H%M%S%fZ')
out=ROOT/'artifacts/notebook_editorial_20261129'/f'run_{stamp}'
out.mkdir(parents=True)
(out/'before.ipynb').write_bytes(path.read_bytes())
protected=[p for folder in [ROOT/'artifacts/analysis',ROOT/'artifacts/eval',
                           ROOT/'manuscript/generated',ROOT/'manuscript/corrected/generated']
           for p in folder.rglob('*') if p.is_file()]
before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in protected}
(out/'protected_before.json').write_text(json.dumps(before,indent=2),encoding='utf-8')
with (ROOT/'docs/decisions.md').open('a',encoding='utf-8') as f:
    f.write('\n| D-45 | Atas permintaan pengguna, rapikan notebook pengumpulan: pembukaan singkat, transisi tujuan→output→interpretasi, pemisahan hasil utama/SHAP/RQ5/DA-GAFS, penomoran lokal, koreksi status R2/HP dan narasi ringkasan gate/cost/VAL, enam ringkasan RQ terpisah. | Review 152 cell notebook dan artefak agregat yang sudah tersimpan. | Perubahan presentasi saja; metode/model/data/config/hasil generator tetap. Riwayat audit diringkas dalam details dan dokumen, bukan dihapus. Dua paper utama dan dua dataset tetap; tidak memuat label individual TEST atau menjalankan ulang penelitian. |\n')

M={
0:'''# DA-GAFS
Direction- and Generalization-Aware Feature Selection for Cross-Source Phishing URL Detection

Project category: General Machine Learning · application project.

We study how lexical URL classifiers transfer between EBBU-2017 (A) and HISPAR–Phishstats (HP, B), and whether selecting fewer features changes performance and cost.

| Stage | Selection and fitting | Evaluation |
|---|---|---|
| Frozen study: RF and LightGBM with ALL, MEAN-PI and STABLE-PI | Source FIT; thresholds on source VAL | Source and target TEST |
| Exploratory diagnostics and DA-GAFS | FIT/VAL; DA-GAFS selection uses labelled FIT of both collections | Target VAL |

Run cells from top to bottom using the `phishresearch` kernel. This notebook reads saved results and demonstrates feature extraction on reserved example domains. It does not retrain models, download datasets, or load individual TEST labels. Full execution requires the local artifacts described in the README.

Sections 0–7 establish data and protocol integrity; 8–9 present frozen results and corrected attributions; 10–11 examine exploratory diagnostics and DA-GAFS; 12 summarizes the findings.''',
1:'''## Study context

The two primary papers are [Sánchez-Paniagua et al. (2022)](https://doi.org/10.1109/ACCESS.2022.3168681), on URL classifiers and login representativeness, and [Rashid et al. (2024)](https://doi.org/10.1016/j.comnet.2024.110398), on transfer and UDA. Both full texts have been reviewed. We use EBBU/HP, not the 2022 paper's PILU dataset, and do not reproduce either paper's best system.

The questions are transfer loss (RQ1), stability versus mean-importance selection at matched budget (RQ2), computational cost (RQ3), model attributions (RQ4), error patterns (RQ5), and multi-source DA-GAFS selection (RQ6). ALL is the full-feature baseline; matched-k MEAN-PI controls the ranking comparison. RQ5/RQ6 are exploratory.

The assignment scope is two primary papers and two datasets. Supporting citations and detailed provenance are in the manuscript and `docs/project_positioning.md`.''',
2:'''## Part 0 · Environment
First establish the project environment and verify the saved protocol. These checks make later tables traceable to the same experiment.''',
3:'''### Step 0.0: Check package versions
Compare the current kernel with the versions recorded in `requirements.lock`. A mismatch stops execution before results are loaded; select `Python 3.10 (phishresearch)` in Jupyter or VS Code.''',
5:'''### Step 0.1: Locate the project and import display helpers
Resolve the repository root and load the package. The remaining cells use paths relative to this root.''',
7:'''### Step 0.2: Load the protocol and dataset registry
Verify the freeze, then inspect the split seed, feature budgets, model parameters and source commits used by the saved experiment.''',
9:'''### Step 0.3: Inspect the computing environment
Record library versions, CPU and memory. Timing results later in the notebook apply to their reported measurement environment, not every machine.''',
11:'''### Step 0.4: Define the artifact check
The helper below checks that required saved files exist. It does not create or replace research results.''',
13:'''## Part 1 · Dataset provenance
With the environment established, inspect the files behind the two collections. EBBU's phishing URLs came from PhishTank and its benign URLs from Yandex search results, according to Rashid §4.2. Rashid compiled HP from HISPAR benign URLs and Phishstats phishing feeds collected during June–August 2022, filtered to scores above five.

Exact EBBU collection dates and the HP benign collection date are not established here. Pinned repository commits identify the reused files; no dataset URLs are opened.''',
14:'''### Step 1.1: Locate the acquisition manifest
Acquisition has already run. Check that its manifest is available without starting another download.''',
16:'''### Step 1.2: Inspect file provenance and counts
The manifest records commits, file sizes and SHA256 hashes. Compare each file's observed and expected counts; source totals are reported separately.''',
18:'''## Part 2 · Cleaning and cohort construction
The manifests identify the inputs. Next inspect how parsing, deduplication and removal of shared domains produced the analysis cohorts.''',
19:'''### Step 2.1: Load the saved audit
The audit records quarantined inputs and counts after each cleaning stage. Parsing and feature extraction are offline.''',
21:'''### Step 2.2: Inspect HP label-mapping evidence
The original EBBU join supports the repository's numeric convention. The completed HP audit independently matches both classes in all three original splits to Table 1 of Rashid: 0 = benign, 1 = phishing. The output below reads saved aggregates only. Count agreement supports the encoding; it does not verify every URL's label.''',
23:'''### Step 2.3: Follow cohort attrition
Read the retained counts after each stage. Each removed URL is assigned to its first removal reason, so losses are not counted twice.''',
25:'''### Step 2.4: Reconcile removal reasons
Recount dataset IDs and removal reasons from label-free metadata. This checks the audit totals independently of the presentation table.''',
27:'''### Step 2.5: Check overlap removal
Registered domains shared by A and B are removed from both collections. The post-purge intersection must be zero; the class losses describe how this curation changes the benchmark population.''',
29:'''### Step 2.6: Inspect the largest remaining domains
Large domains receive more weight in URL-level metrics. Their sizes motivate domain-cluster intervals and the domain-balanced comparison shown later.''',
31:'''## Part 3 · Domain-disjoint partitions
The cleaned cohorts are now divided by whole registered domains. In the frozen study, FIT is used for selection and fitting, source VAL for thresholds, and TEST for final evaluation. The exploratory sections declare their different FIT/VAL roles separately.''',
32:'''### Step 3.1: Inspect partition sizes and prevalence
Read saved split aggregates to see how close the domain-group assignment comes to the planned 60/20/20 proportions. Whole domains remain intact, so exact row ratios are not forced.''',
34:'''### Step 3.2: Check domain separation
Compare group membership between partitions and sources. Every intersection should be zero; the helper rejects overlap.''',
36:'''### Step 3.3: Check the development loader boundary
Demonstrate that `load_dev` refuses TEST before returning data. This is a software control, not proof of absolute blinding.''',
38:'''## Part 4 · Lexical representation
After checking membership, inspect the model inputs. The 37 features are deterministic properties of URL strings; source identity, domains and raw strings are not model features.''',
39:'''### Step 4.1: Inspect parsing and domain grouping
Use reserved documentation examples to show normalization, explicit ports and invalid-input quarantine. Host case is normalized while path, query and fragment case is retained.''',
41:'''### Step 4.2: Inspect feature values
Apply the extractor to the valid examples. This demonstrates feature meaning without loading research labels or accessing a website.''',
43:'''### Step 4.3: Check selected-feature extraction
Compare a selected subset with the same columns from ALL. Equal values verify that computing fewer features preserves their definitions.''',
45:'''## Part 5 · Source-only selection and fitting
The representation is fixed. Review the saved development sequence: nested domain folds select k using FIT only; final source-FIT models then receive thresholds chosen on source VAL. These cells inspect completed runs rather than fit new models.''',
46:'''### Step 5.1: Locate both development runs
Require the saved selector and cross-validation outputs for A and B before comparing them.''',
48:'''### Step 5.2: Inspect selected feature budgets
Budgets were selected per source, classifier, selector and seed. Here they coincide across selectors, allowing a matched-k ranking comparison.''',
50:'''### Step 5.3: Inspect the evidence for k
Compare outer holdout AP across candidate budgets. The selection rule favors the smallest budget within the prespecified AP tolerance of the best.''',
52:'''### Step 5.4: Inspect permutation importance on FIT
Bars summarize PI across folds and seeds. The highlighted features have positive, top-12 importance in every source-domain fold for each seed.''',
54:'''### Step 5.5: Inspect subset membership
List the seed-17 selected features. Equal feature counts do not imply equal membership or fitted tree structure.''',
56:'''### Step 5.6: Inspect development time and selector lineage
Review fitting/selection cost and check that full-FIT selector hashes differ from outer-training hashes. This supports the nested-selection boundary.''',
58:'''## Part 6 · Frozen experiment
Once both development directions were complete, their inputs, parameters and bundles were frozen. Verify that this saved plan still matches the files used for evaluation.''',
59:'''### Step 6.1: Verify the freeze
Check hashes and summarize the frozen plan. Approval metadata and decision history remain in `docs/decisions.md`.''',
61:'''### Step 6.2: Demonstrate tamper rejection
Modify a temporary copy of the manifest. Verification should reject the copy while leaving the actual freeze unchanged.''',
63:'''## Part 7 · Saved final evaluation
The fixed plan can now be linked to its saved evaluation. Each source model uses the same source-VAL threshold on both source and target TEST; nothing is refitted here.''',
64:'''### Step 7.1: Verify evaluation provenance
Check the saved prediction hash and inspect file metadata and aggregate metric counts. Individual TEST labels are not loaded.''',
66:'''### Step 7.2: Inspect the original metric-recomputation check
Show the evaluator's saved recomputation result after verifying prediction integrity. This is evidence from the original check, not a new label-based recomputation by this notebook.''',
68:'''## Part 8 · Frozen results: transfer, selection and cost
The protocol and evaluation provenance have been checked. Use the saved aggregates below to answer RQ1–RQ3, keeping the threshold policy and unit of weighting explicit.''',
69:'''### Step 8.1: Load the result summaries
Check that the analysis refers to the same freeze and evaluation run. Then load the tables used for performance comparisons.''',
71:'''### RQ1 · Transfer between collections
Start with ALL features to separate the basic transfer question from feature selection.''',
72:'''### Step 8.2: Inspect primary-threshold F1
Compare the mean over three seeds with 95% domain-cluster intervals. Each model's threshold maximizes F1 on source VAL.''',
74:'''### Step 8.3: Compare all four evaluation cells
View internal and cross-source results side by side. A strong internal score alone does not establish transfer performance.''',
76:'''### Step 8.4: Inspect transfer differences
Transfer drop is source-TEST F1 minus target-TEST F1 in percentage points. A negative drop denotes a higher target score, not necessarily a more general model.''',
78:'''### Step 8.5: Compare metrics and weighting
Inspect AP, MCC and domain-balanced F1 alongside URL-weighted F1. Domain-balanced weights give each domain equal total weight; they do not average per-domain F1 scores.''',
80:'''### Step 8.6: Inspect the low-FPR operating point
Apply the threshold chosen for source-VAL FPR ≤1% to TEST. Compare achieved FPR and recall; these differ from the F1-max operating point above.''',
82:'''### RQ2 · Stability at matched budget
With transfer established, compare the ranking rules at equal k, then use ALL to assess the cost of selecting a subset.''',
83:'''### Step 8.7: Inspect the primary matched-k contrasts
Read STABLE-PI minus MEAN-PI target F1 using paired domain-bootstrap intervals. Both arms and all seeds share the same resampled domains.''',
85:'''### Step 8.8: Plot the primary contrasts
Compare effect sizes and uncertainty against the prespecified practical band. An interval crossing zero is not a test of equivalence.''',
87:'''### Step 8.9: Inspect secondary comparisons
Compare selected subsets against ALL and each other at their chosen budgets. Interpret budget and membership changes together.''',
89:'''### Step 8.10: Plot the secondary comparisons
Check whether gains over another selector also hold against ALL. These comparisons are secondary to the matched-k contrasts.''',
91:'''### RQ3 · Computational cost
Next assess whether reduced feature sets save detection time, distinguishing extraction from prediction and end-to-end latency.''',
92:'''### Step 8.11: Inspect latency by stage
Compare median microseconds per URL for parsing/features, prediction and full detection. Batch size and inference threads are reported separately.''',
94:'''### Step 8.12: Compare latency with ALL
A ratio below one indicates a lower measured latency. The protocol's practical reduction threshold is 10%; small differences should not be generalized across machines.''',
96:'''### Step 8.13: Inspect the latency breakdown
Use the plot to identify which stage dominates each configuration. Fewer features need not reduce per-tree prediction overhead.''',
98:'''### Step 8.14: Inspect model size and fitting cost
Complement inference time with serialized size, load time and training cost. These quantities describe different deployment and development constraints.''',
100:'''## Part 9 · Corrected model attributions (RQ4)
Performance and cost do not show which features a model uses. Inspect saved TreeExplainer outputs on the actual classifiers. The active explanations are a post-hoc correction, so their scope remains exploratory.''',
101:'''### Step 9.1: Check additivity and ranking agreement
Verify the correction manifest before using its outputs. Additivity checks numerical consistency with model probabilities; source–target rank agreement is descriptive, not causal. Historical diagnostics remain available in the expandable note.''',
103:'''### Step 9.2: Compare source and target attribution rankings
Plot the corrected seed-17 ALL explanations. Compare rankings for the same fitted model under different input populations.''',
105:'''### Step 9.3: Inspect local attribution patterns on HP
The beeswarm shows corrected explanations for HP-trained LightGBM on its source cohort. Feature values and attribution magnitudes are distinct quantities.''',
107:'''### Step 9.4: Inspect the same model on EBBU
Keep the fitted model and background fixed while changing the explained cohort. Differences may reflect input-distribution changes rather than explanation failure.''',
109:'''## Part 10 · Exploratory baselines and error patterns (RQ5)
The frozen results describe transfer differences. The following diagnostics examine possible associated patterns using FIT/VAL only: LogReg and HTTPS-rule baselines, a no-HTTPS ablation, feature distributions and error slices. Target VAL is not used to fit these models or choose their thresholds.''',
110:'''### Step 10.1: Load the verified diagnostic run
Check the saved manifest and output hashes. Its partition and access fields identify this as an exploratory FIT/VAL analysis.''',
112:'''### Step 10.2: Inspect class-conditional feature distributions
Compare lengths, host structure and HTTPS usage in source FIT. This is descriptive EDA; it does not isolate why any particular prediction failed.''',
114:'''### Step 10.3: Compare class associations across sources
Cohen's d is the standardized phishing-minus-benign mean difference on FIT. Opposite signs identify associations that reverse between these collections.''',
116:'''### Step 10.4: Compare baselines and the no-HTTPS ablation
Read target-VAL results at source-VAL thresholds. Source-VAL F1 is optimistic because it also chooses the threshold; frozen models retain their original thresholds.''',
118:'''### Step 10.5: Compare saved VAL and TEST summaries
Check whether their transfer patterns are similar for these models. Similar F1 values are a descriptive consistency check, not an independent replication or permission to tune on TEST.''',
120:'''### Step 10.6: Inspect paired baseline and ablation contrasts
Compare ALL minus LogReg and ALL minus no-HTTPS using the same resampled domains. The ablation measures a pipeline difference, not a universal causal effect of HTTPS.''',
122:'''### Step 10.7: Locate errors by predefined slice
FPR is the fraction of benign URLs flagged; FNR is the fraction of phishing URLs missed. Compare slices rather than interpreting aggregate F1 as uniform performance.''',
124:'''### Step 10.8: Inspect fixed-rule error examples
Show the five highest-scored false positives and lowest-scored false negatives per direction. URLs are defanged examples from target VAL and are not opened.''',
126:'''### Step 10.9: Inspect domains where errors cluster
Review the registered domains with the most target-VAL errors. This complements slice rates and connects the analysis to domain weighting.''',
128:'''## Part 11 · Exploratory DA-GAFS selection (RQ6)
The error diagnostics motivate examining both collections during selection. DA-GAFS uses labelled FIT from A and B to choose features, budget and classifier combination; predictors fit source FIT, thresholds use source VAL, and transfer is measured on target VAL.

| Component | Definition |
|---|---|
| C1 | S: positive top-12 share of saved PI vectors; I: pooled normalized importance |
| C2 | D = 0 for opposite marginal association signs with magnitude ≥0.10 in both sources; otherwise 1 |
| C3 | Rank by G = D·(I+S)/2, with ungated score and feature ID as tie-breaks |
| C4 | Cheapest ranking prefix within 0.01 of that ranking's best mean cross-source FIT AP |
| C5 | Cheapest equal-weight classifier combination within 0.01 of the best mean FIT AP |

XS-I uses I alone; XS-IS uses (I+S)/2. This is multi-source selection within EBBU/HP, not source-only selection. Full definitions and timing details are in the manuscript Methods.''',
129:'''### Step 11.1: Load the verified DA-GAFS run
Check the manifest, declared data access and saved output hashes before reading component results.''',
131:'''### Step 11.2: Inspect direction conflicts
Positive r means larger feature values associate with phishing. A conflict requires opposite signs and |r| ≥0.10 in both sources. Host-label and subdomain counts meet the rule; query presence does not. Bootstrap sign stability is a diagnostic, not the gate criterion.''',
133:'''### Step 11.3: Inspect the combined ranking
Compare pooled importance I, stability S and gated score G. Zero G demotes a conflict but does not exclude it permanently; F23 returns in the final prefix.''',
135:'''### Step 11.4: Inspect budget selection
Each curve evaluates ranking prefixes of length 1–37. Circles mark the cheapest prefix within 0.01 AP of its own ranking's best; cost is the additive parsing-plus-feature estimate.''',
137:'''### Step 11.5: Compare target-VAL performance
Compare source-only models, DA-GAFS and its ablations. Equal-budget contrasts address ranking changes; comparisons with source-only STABLE-PI also change label access.''',
139:'''### Step 11.6: Inspect paired component contrasts
Read a-minus-b target F1 and 95% paired domain-bootstrap intervals. Gate effects differ by classifier; coincident XS-I/XS-IS sets at k=35 leave C1's incremental effect unidentified there.''',
141:'''### Step 11.7: Inspect classifier-combination selection
The seven combinations are selected by mean cross-source FIT AP and additive cost, using seed-17 members. This FIT selection table does not evaluate every combination on VAL.''',
143:'''### Step 11.8: Inspect post-hoc compact subsets
After inspecting the FIT sweep, each ranking was evaluated at its own rule-chosen k. At k=35 XS-I and XS-IS select the same set; that does not make every ablation identical to ALL. The compact-subset comparison is post-hoc and changes budget and label access relative to STABLE-PI.''',
145:'''### Step 11.9: Compare additive and measured extraction costs
Check the additive parsing-plus-feature estimate against direct parsing-and-extraction measurements. Neither quantity includes the complete detection pipeline's prediction latency.''',
147:'''### Interpretation boundary
The main TEST contrasts were frozen; corrected SHAP, RQ5 and DA-GAFS are exploratory. Domain-bootstrap intervals condition on the saved models, seeds and split. Conclusions concern these two historical collections and do not establish deployment or temporal robustness.

<details>
<summary>Provenance and historical audit notes</summary>

R2's full-text review and HP class-count crossvalidation are complete; the mapping evidence is not a per-URL label audit. The original SHAP additivity failures and legacy loader deviation remain recorded in `docs/protocol_v2_corrections.md` and `docs/decisions.md`. The active correction is label-free and separately verified. Submission administration is tracked in `docs/submission_checklist.md`.

</details>''',
148:'''## Part 12 · Findings by research question
The following six summaries use the verified aggregates above. Read each result with its evaluation partition, threshold policy and comparison baseline.''',
151:'''### Closing interpretation
Source-domain stability helps at matched budget in one transfer direction but does not recover ALL-feature performance. The compact XS-I result is post-hoc, while the complete DA-GAFS ranking and gate show mixed effects. These findings support a bounded two-dataset comparison rather than a universally superior selector.

Code, tables and manuscript should be read together. The active report is `manuscript/corrected/main.pdf`; execution evidence is in `artifacts/notebook_audit/execution.json`.''',
}
for i,text in M.items():
    assert nb.cells[i].cell_type=='markdown'
    nb.cells[i].source=text.strip()

# Display only current, aggregate mapping evidence alongside the original join.
nb.cells[22].source='''HP_ENCODING = read_json(P.artifacts / "publication_corrections/hp_encoding.json")
if HP_ENCODING["freeze_hash"] != FREEZE["freeze_hash"]:
    raise GateError("HP mapping evidence belongs to another freeze")
display(pd.Series({"encoding": HP_ENCODING["mapping"],
                   "evidence": HP_ENCODING["evidence_kind"],
                   "original EBBU join agreement": AUDIT["label_mapping_check"]["agreement"]}).to_frame("value"))
pd.DataFrame(HP_ENCODING["published_table_1"]).T.rename_axis("original split")'''
# Keep provenance in the repository, avoiding a long administrative row in the flow.
nb.cells[60].source='''stage("freeze", P.freeze)
FREEZE = verify_freeze(P.freeze, ROOT)
pd.Series({"freeze hash": FREEZE["freeze_hash"], "files hashed": len(FREEZE["body"]["file_hashes"]),
           "model bundles": len(FREEZE["body"]["plan"]), "verification": "passed"}).to_frame("value")'''
source=nb.cells[70].source
a=source.index('recovery_path = ');b=source.index('MAIN = ',a)
nb.cells[70].source=source[:a]+source[b:]
nb.cells[102].source='''LEGACY_SS = pd.read_csv(A / "shap_summary.csv")
LEGACY_FAILURES = LEGACY_SS[LEGACY_SS.additivity_max_abs_err > 1e-6]
correction = viz.verify_shap_correction(P, FREEZE)
if correction is None:
    raise GateError("Verified exploratory SHAP correction required for the current notebook")
SHAP_A, correction_manifest = correction
SS = pd.read_csv(SHAP_A / "shap_summary.csv")
SC = pd.read_csv(SHAP_A / "shap_compare.csv")
SHAP_FAILURES = SS[SS.additivity_max_abs_err > 1e-6]
display(pd.Series({"analysis": "exploratory corrected SHAP", "cohorts checked": len(SS),
                   "cohorts exceeding tolerance": len(SHAP_FAILURES),
                   "maximum absolute additivity residual": SS.additivity_max_abs_err.max()}).to_frame("value"))
display(SC.round(3))
display(Markdown("<details><summary>Historical SHAP diagnostics</summary>\\n\\n"
                 f"The preserved v1 outputs have {len(LEGACY_FAILURES)}/{len(LEGACY_SS)} cohorts above the existing "
                 "1e-6 additivity tolerance. Those outputs were not overwritten. Plots below use the verified "
                 "post-hoc correction; model fits and classification scores are unchanged. Additivity alone does not "
                 "establish explanation faithfulness. Details: `docs/protocol_v2_corrections.md`.\\n\\n</details>"))'''

# Divide the long final code cell into one independently readable summary per RQ.
old=nb.cells[150].source
starts=[0,old.index('L.append("\\n**RQ2'),old.index('rel = viz.relative_latency_table'),
        old.index('st = SC['),old.index('XG = XM.'),old.index('DGM = pd.read_csv')]
ends=starts[1:]+[old.index('display(Markdown("\\n".join(L)))')]
summary=[]
titles=['Transfer at source-locked thresholds','Stability at matched budget','Detection cost',
        'Corrected attributions','Exploratory baselines and errors','Exploratory DA-GAFS']
interpretations=[
    'Separate internal and cross-source F1 before interpreting the direction of transfer.',
    'Compare STABLE-PI with MEAN-PI at equal k, then check the secondary comparison with ALL.',
    'Report latency ratios for their batch/thread setting rather than as a universal speedup.',
    'Summarize rank agreement on the corrected cohorts with descriptive scope.',
    'Summarize target-VAL baselines and the signed ALL-minus-no-HTTPS contrast.',
    'Keep matched-budget component effects distinct from post-hoc compact-subset results.'
]
for j,(a,b) in enumerate(zip(starts,ends)):
    src=old[a:b].strip()
    if j:
        src='L = []\n'+src
    if j==4:
        src=src.replace('Removing HTTPS lowers LightGBM transfer F1 by ',
                        'LightGBM target-VAL F1 differences (ALL minus no-HTTPS) are ')
    if j==5:
        src=src.replace('(the gate removes the strongest cross-source cue)',
                        '(conflicts are demoted in the ranking, and F23 is retained)')
        src+='''\nL.append("The gate contrast has classifier-specific effects. At matched k, XS-I and XS-IS select the same set, "
         "so C1 is not isolated there. XS-I versus STABLE-PI changes budget and label access; its timing ratio "
         "covers parsing and extraction, not full detection latency.")'''
    src+='\n\ndisplay(Markdown("\\n".join(L)))'
    summary.extend([nbformat.v4.new_markdown_cell(f'### Step 12.{j+1}: {titles[j]}\n\n{interpretations[j]}'),
                    nbformat.v4.new_code_cell(src)])
nb.cells=nb.cells[:149]+summary+nb.cells[151:]
# Make heading levels consistent and remove excessive blank lines.
for c in nb.cells:
    if c.cell_type=='markdown':
        c.source=re.sub(r'\n{3,}','\n\n',c.source).strip()
        c.source=re.sub(r'^(#{2,3} [^\n]+)\n(?!\n)',r'\1\n\n',c.source,flags=re.M)
nbformat.validate(nb)
nbformat.write(nb,path)
(ROOT/'artifacts/notebook_editorial_20261129/latest.json').write_text(
    json.dumps({'artifact':str(out.relative_to(ROOT))},indent=2),encoding='utf-8')
print(json.dumps({'audit':str(out.relative_to(ROOT)), 'cells':len(nb.cells),
                  'code_cells':sum(c.cell_type=='code' for c in nb.cells),
                  'markdown_words':sum(len(c.source.split()) for c in nb.cells if c.cell_type=='markdown')},indent=2))
