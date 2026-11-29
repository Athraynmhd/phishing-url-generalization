"""Editorial clarification only; no experiment or generated number edits."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / 'manuscript/corrected/sections'
def replace(path, old, new):
    text = path.read_text(encoding='utf-8')
    if old not in text:
        raise RuntimeError(f'Missing editorial anchor: {path}: {old[:70]}')
    path.write_text(text.replace(old, new), encoding='utf-8')

abstract = r'''\begin{abstract}
Lexical phishing detectors can perform well within one collection and deteriorate on another. We compare random forest (RF) and LightGBM on a curated, domain-disjoint EBBU-2017/HISPAR--Phishstats benchmark. A frozen source-only study selects features on source FIT, calibrates thresholds on source VAL, and evaluates both transfer directions on TEST. LightGBM ALL-feature test F1 is \res{F1ABLGBMALL} from EBBU to HP and \res{F1BALGBMALL} in reverse. Source-domain stability improves compact subsets over mean-importance ranking in the harder direction but does not recover ALL-feature performance. We then explore DA-GAFS: cross-source stability, directional consistency, unified ranking, cost-aware feature budgets, and classifier-combination selection. This stage uses labelled FIT from both collections for selection and evaluates transfer on target VAL; it does not test an unseen third collection. The full framework retains \res{gK} of 37 features. Its direction gate changes ranking rather than permanently excluding conflicts, and its matched-budget F1 effects differ between classifiers. In a post-hoc evaluation, the pooled-importance ablation XS-I retains \res{hKI} features at \res{hRelI} of ALL's parsing-and-extraction time. On HP-to-EBBU VAL it improves over source-only STABLE-PI by \res{gDRISTB} (RF) and \res{gDLISTB} (LightGBM), but differs from ALL by \res{gDRIALB} and \res{gDLIALB}, respectively. These comparisons also change budget and label access. The ensemble rule selects LightGBM alone. Results support a bounded empirical comparison of transfer and cost; they do not establish a universally superior selector or a causal explanation of source differences.
\end{abstract}
'''
(BASE / 'abstract.tex').write_text(abstract, encoding='utf-8')

p = BASE / 'methods.tex'
replace(p, r'\subsection{Data and cohort construction}', r'''\subsection{Data and cohort construction}
\textit{Collection provenance.} EBBU-2017 originates from the Sahingoz and Buber research dataset, not from the 2022 primary paper. The account in Rashid et al.~\cite[Sec.~4.2]{rashid2024} traces its phishing URLs to PhishTank and its benign URLs to high-ranked results from keyword queries to the Yandex search API. This is a collection-based labelling assumption, not a fresh verification of every URL. Exact collection dates are not established by our pinned files; the dataset name is not treated as an exact timestamp. Rashid et al. compiled HP~\cite[Sec.~4.3]{rashid2024}: benign URLs came from HISPAR (25 URLs per domain across 1,850 domains), and phishing URLs from Phishstats feeds dated 19 June--26 August 2022, filtered to scores greater than five, deduplicated and sampled to balance the classes. The benign collection date is not established here. Our study reuses repository snapshots and performs no new crawling or live label verification. The 2022 primary paper motivates classifier choice and representativeness; its PILU data are not used. The following repository provenance identifies the bytes used, separately from these original collection processes.
''')
replace(p, 'Each URL is grouped by its registered domain under the ICANN section of a frozen Public Suffix List snapshot;', 'Each URL is grouped by its registered domain under the ICANN section of a frozen Public Suffix List snapshot (2025-04-07, commit \\texttt{5fc8d12}; snapshot hash in the audit manifest);')
replace(p, 'VAL only for thresholds, and TEST once, after freezing.', 'source VAL for thresholds, and TEST once, after freezing. These roles describe the frozen study; the explicitly labelled RQ5/RQ6 extensions below reuse FIT/VAL under different selection-access assumptions.')
start = p.read_text(encoding='utf-8')
a = start.index('DA-GAFS (Direction-Aware, Generalization-Aware Feature Selection)')
b = start.index('\\subsection{Protocol control}', a)
new = r'''DA-GAFS (Direction-Aware, Generalization-Aware Feature Selection) is an exploratory extension specified after frozen evaluation and before its own runs. Selection uses labelled FIT from both collections, including target-collection FIT for choosing features, budget and classifier combination. Each direction's final predictor is fitted only on source FIT; its threshold comes from source VAL and transfer is evaluated on target VAL. Thus evaluation holds out domains within collections already used for selection, not an entirely unseen collection. RQ6 never reads TEST.

\textit{C1: cross-source stability and importance.} The saved full-FIT PI vectors (two sources, three seeds and three folds) are hash-verified against the freeze. $S_f$ is the fraction of 18 vectors with positive PI and top-12 rank. Within each source, mean PI is divided by its maximum and clipped below at zero; an all-nonpositive source gives zero importance. $I_f$ averages the two normalised source values with equal weight.

\textit{C2: marginal directional consistency.} For feature $f$, $r_{s,f}=2\mathrm{AUC}_{s,f}-1$ measures its rank-biserial association with phishing on source $s$'s FIT. A conflict requires opposite signs and $\min_s|r_{s,f}|\ge0.10$. Then $D_f=0$, otherwise $D_f=1$. This decision uses point estimates; 200 domain-bootstrap replicates diagnose sign stability and do not determine the gate.

\textit{C3: ranking.} DA-GAFS sorts by $G_f=D_f(I_f+S_f)/2$, then by $(I_f+S_f)/2$, both descending, and then ascending feature ID. XS-I sorts by $I_f$; XS-IS sorts by $(I_f+S_f)/2$; their ties use ascending feature ID. A zero gated score demotes a feature but does not remove it from the candidate list: a sufficiently long prefix can include it.

\textit{C4: budget.} For each ranking prefix $k=1,\ldots,37$, LightGBM (frozen parameters, seed 17) is fitted in each direction on source FIT and scored on target FIT. The objective is the equally weighted mean of the two average precisions (AP). Estimated cost is parsing plus the sum of individual feature costs, measured on 2,000 sampled FIT URLs per collection with warm-up and the median of five repetitions. Each ranking independently chooses its cheapest prefix within 0.01 AP of its own best; cost ties choose the smaller prefix. This rule need not choose a point on the frontier pooled across rankings. Direct parsing-and-extraction timings reported for selected subsets are distinct from this additive selection-cost model and from end-to-end detection latency.

\textit{C5: classifier combination.} RF, LightGBM and LogReg use the selected DA-GAFS features. All seven nonempty, equal-weight probability combinations are compared by mean target-FIT AP over the two directions at seed 17. Prediction cost is the median of 20 timed repetitions after warm-up on a batch of 1,024 source-FIT feature rows, with one inference thread; member costs are summed and added to extraction cost, then averaged over directions. The cheapest combination within 0.01 AP of the best is selected; exact cost ties follow the stored alphabetical combination order. Source-VAL thresholds are chosen separately for evaluated predictors. VAL results compare the selected combination and the full three-member ensemble, not every candidate combination.

\textit{Ablations and estimands.} Component comparisons at the DA-GAFS budget use paired target-VAL domain-bootstrap F1 differences. XS-I and XS-IS happen to select the same set at that budget, so it cannot identify C1's incremental effect there. After inspecting the FIT sweep, we additionally evaluated each ranking at its own rule-chosen budget; these compact-subset results are post-hoc. Comparing these subsets with source-only STABLE-PI changes both feature budget and access to labelled collections and cannot isolate either factor. Confidence intervals are 95\%, conditional on the fixed models, seeds and split.

'''
p.write_text(start[:a] + new + start[b:], encoding='utf-8')

p = BASE / 'introduction.tex'
replace(p, 'Exploratory diagnostics that explain the asymmetry:', 'Exploratory diagnostics that describe patterns associated with transfer asymmetry:')
replace(p, 'Its lesson is negative for the direction gate and positive for cross-source evidence: a reversed marginal association does not make a feature useless across sources, whereas cross-source importance yields a compact subset that, in a post-hoc evaluation, transfers far better from HP to EBBU than the smaller source-only subset.', 'Its direction-gate effects differ by classifier. A pooled-importance ablation yields a compact subset with higher HP-to-EBBU F1 than the smaller source-only subset in a post-hoc evaluation; this changes both budget and label access and does not isolate the value of cross-source evidence.')
replace(p, 'a multi-objective accuracy--cost budget', 'a multi-objective AP--cost budget')

p = BASE / 'results.tex'
replace(p, 'but lowers transfer F1 by', 'and changes transfer F1 (no-HTTPS minus ALL) by')
replace(p, 'and by \\res{xDRFnoHA} and \\res{xDRFnoHB} for RF.', 'and by \\res{xDRFnoHA} and \\res{xDRFnoHB} for RF.')
replace(p, 'It is also period-dependent:', 'Its prevalence differs between these collections; collection process and period are not separated by this comparison:')
replace(p, 'Moving it to the end of the ranking caps the cross-source AP on FIT of every DA-GAFS prefix that excludes it at', 'Among the evaluated DA-GAFS prefixes that do not yet include it, the maximum cross-source FIT AP is')
replace(p, 'The cost rule therefore chose', 'The cost rule chose')
replace(p, 'DA-GAFS stays within the 0.01 band of ALL in all four cells', 'DA-GAFS point differences from ALL fall within the preselected 0.01 F1 band in all four cells; this is not an equivalence test. F23 is retained in the final subset. DA-GAFS')
replace(p, 'Because this subset keeps the subdomain count, its gain comes from importance measured in \\emph{both} collections.', 'XS-I retains the subdomain count, but these comparisons do not isolate its contribution: membership, budget and access to labelled collections also differ.')
replace(p, 'On target VAL the three-model average would have lost', 'On target VAL the F1 difference (three-model average minus selected LightGBM) is')
replace(p, 'F1 from HP to EBBU, largely because LogReg transfers poorly (RQ5). C5 thus avoided a harmful combination; no combination beat the best single model.', 'from HP to EBBU. LogReg also transfers poorly in RQ5, but its causal contribution to this ensemble difference is not isolated. No candidate combination had higher mean FIT selection AP than the best single model; the VAL comparison reported here covers only the selected predictor and the full ensemble.')
replace(p, r'\res{nBoot} replicates). $^\dagger$Post-hoc.', r'\res{nBoot} replicates; 95\% CI; differences are $a-b$). $^\dagger$Post-hoc.')

p = BASE / 'discussion.tex'
t = p.read_text(encoding='utf-8')
a=t.index('\\textit{Findings for the five DA-GAFS components.}')
b=t.index('\\textit{Relation to the primary papers.}',a)
t=t[:a]+r'''\textit{Findings for the five DA-GAFS components.} The post-hoc XS-I ablation uses pooled importance, not the C1 stability term. Its HP-to-EBBU improvements over STABLE-PI therefore do not establish C1's benefit, and the comparison also changes budget and label access. At matched $k=\res{gK}$, XS-I and XS-IS select identical sets, leaving C1's incremental effect unidentified. The C2/C3 ranking demotes conflicts but allows them back into long prefixes; the final DA-GAFS subset retains F23. Its matched-budget HP-to-EBBU gate contrast is \res{gDRDAISB} \res{gDRDAISBCI} for RF and \res{gDLDAISB} \res{gDLDAISBCI} for LightGBM. These are mixed classifier-specific effects, not a general benefit or failure. Prefixes differ in multiple features, so their AP pattern does not prove an interaction mechanism or the isolated effect of F23. C4 chooses 35 features for DA-GAFS and 12 for XS-I under its per-ranking AP tolerance. The XS-I timing ratio describes parsing and extraction on the RQ6 pool, not an end-to-end speedup. C5 selects LightGBM on FIT and the full ensemble has lower target-VAL F1 in the harder direction; this does not identify which member caused the difference. Selection used labelled FIT of both collections, so evidence of transfer to an entirely unseen collection requires a third source.

'''+t[b:]
t=t.replace('The direction-aware gate, the most novel component, did not improve transfer. The study delivered a negative result with a plausible mechanism: a lexical detector that looks strong on one collection can depend on period-specific cues such as HTTPS.', 'The direction-aware ranking had mixed effects by classifier. The study identifies associations between lexical cues and observed errors; period, collection process and prevalence remain confounded, so it does not establish a temporal or causal mechanism.')
t=t.replace('ALL keeps more redundant cues and so has more ways to recover when one cue fails.', 'ALL retains a broader feature set; whether redundancy explains its advantage was not tested.')
p.write_text(t,encoding='utf-8')

p=BASE/'conclusion.tex'
t=p.read_text(encoding='utf-8'); a=t.index('Exploratory baselines and error analysis'); b=t.index('The contribution is',a)
t=t[:a]+r'''Exploratory FIT/VAL diagnostics (RQ5) describe differences in HTTPS prevalence, host structure and error slices without isolating their causes. DA-GAFS (RQ6) uses labelled FIT from both collections for selection. Its complete ranking retains \res{gK}/37 features, including the reversed subdomain cue; direction-gate effects are negative for RF and positive for LightGBM in the matched-budget HP-to-EBBU contrast. C1's incremental effect is not identified at that budget. The post-hoc pooled-importance ablation XS-I retains \res{hKI} features at \res{hRelI} of ALL's parsing-and-extraction time. Its HP-to-EBBU VAL F1 differences from ALL are \res{gDRIALB} (RF) and \res{gDLIALB} (LightGBM); its advantages over STABLE-PI also change budget and label access. The FIT-based ensemble rule selects LightGBM alone. '''+t[b:]; p.write_text(t,encoding='utf-8')
p=BASE/'future.tex'
replace(p, 'The marginal direction gate removed a reversed but useful cue;', 'The marginal direction gate demoted a reversed cue that re-entered the final prefix;')
replace(p, 'or penalising rather than excluding conflicts,', 'or using a softer penalty for conflicts,')

p=ROOT/'slides/slides.tex'
replace(p, r'\key{No} target data at all; domain-disjoint splits; both directions', r'v1: no target data for learning; identities used for purge. RQ6: labelled target FIT for selection')
replace(p, 'accuracy--cost budget', 'AP--cost budget')
replace(p, 'C4: the gate costs accuracy, so the budget rule refuses to compress', 'C4: selected budgets differ across rankings')
replace(p, r'Without the subdomain count, cross-source AP $\le$', r'For evaluated DA-GAFS prefixes before F23 enters, FIT AP $\le$')
replace(p, r'\item At $k$=\res{gK}, XS-I and XS-IS choose the same set: C1 not separable there.', r'\item F23 returns in the final DA-GAFS prefix. Prefixes change multiple features; no isolated F23 effect is established. At $k$=\res{gK}, XS-I and XS-IS coincide: C1 is not separable.')
replace(p, r'\item DA-GAFS $\approx$ ALL:', r'\item DA-GAFS point differences from ALL are within 0.01 F1 (no equivalence test):')
replace(p, r'RF vs.\ ALL \res{gDRIALB}.', r'vs.\ ALL: RF \res{gDRIALB}, LightGBM \res{gDLIALB}. Budget and label access differ from STABLE-PI.')
replace(p, r'the 3-model average would lose', r'the 3-model minus selected F1 difference is')
a=(t:=p.read_text(encoding='utf-8')).index('\\begin{frame}{Component findings}'); b=t.index('% ------------------------------------------------------------------ DISCUSSION',a)
t=t[:a]+r'''\begin{frame}{Component findings}
\begin{block}{What the ablations identify}
\textbf{C1:} XS-I and XS-IS coincide at matched $k=\res{gK}$; the stability increment is not identified there. The compact post-hoc result belongs to pooled-importance XS-I.\\
\textbf{C2/C3:} gate contrast on HP$\rightarrow$EBBU: RF \res{gDRDAISB} \res{gDRDAISBCI}; LightGBM \res{gDLDAISB} \res{gDLDAISBCI}. Effects differ by classifier; F23 remains selected.
\end{block}
\begin{block}{Selection and cost}
\textbf{C4:} 35 features for DA-GAFS versus 12 for XS-I under per-ranking AP tolerance. Timing ratio covers parsing+extraction only.\\
\textbf{C5:} FIT selects LightGBM alone; VAL compares that choice with the full ensemble. No causal attribution to LogReg is established.
\end{block}
\small\textbf{Limits:} labelled FIT of both collections; one split, three seeds; post-hoc compact-subset evaluation; no unseen third collection.
\end{frame}

'''+t[b:]
t=t.replace('The direction gate, the most novel component, did not help. The errors point to a plausible \\key{mechanism}: period-dependent (HTTPS) and reversed (subdomain) cues.', 'Gate effects differ by classifier. Error slices and HTTPS/host associations describe the benchmark; collection process, period and prevalence are not separated.')
t=t.replace('Select features with evidence from \\key{more than one source}, and keep cues whose marginal direction flips: tree ensembles can still use them.', 'Pooled-importance XS-I is a promising post-hoc compact subset here. Direction reversals alone do not establish which features should be excluded; validation on an untouched third collection is needed.')
p.write_text(t,encoding='utf-8')

p=ROOT/'docs/defense_qa.md'
t=p.read_text(encoding='utf-8')
t+='''\n\n## Klarifikasi hasil untuk defense — 29 November 2026\n\n- Asal koleksi berbeda dari asal file: EBBU berasal dari penelitian Sahingoz/Buber (PhishTank dan hasil Yandex menurut Rashid §4.2); HP dikompilasi Rashid dari HISPAR dan Phishstats (19 Juni–26 Agustus 2022 untuk phishing, skor >5). Repo/commit mengidentifikasi file yang dipakai. Tanggal koleksi EBBU dan benign HP tidak dipastikan oleh audit ini.\n- C1 adalah stabilitas lintas sumber; XS-I hanya memakai pooled importance. XS-I yang berhasil tidak membuktikan manfaat C1. Pada k=35, XS-I dan XS-IS identik.\n- Gate mengubah ranking, bukan menghapus permanen. F23 masuk kembali pada subset DA-GAFS 35 fitur. Kontras gate HP→EBBU: RF −0.007 [−0.011, −0.004], LightGBM +0.006 [+0.002, +0.010]. Jangan menyebut gate selalu merugikan. Angka kutipan ini mengikuti macro hasil, bukan sumber angka naskah.\n- XS-I 12 fitur adalah post-hoc. Terhadap STABLE-PI, budget dan akses label berubah; terhadap ALL, hasil HP→EBBU lebih baik untuk RF dan lebih buruk untuk LightGBM. Rasio biaya 0.53 hanya parsing+ekstraksi.\n- Perbedaan HTTPS, periode dan proses pengumpulan bukan bukti mekanisme kausal. Kinerja LogReg sendiri tidak mengisolasi kontribusinya pada selisih ensemble.\n- Jika jawaban lama di dokumen ini bertentangan dengan klarifikasi tersebut, gunakan klarifikasi ini dan naskah terbaru.\n'''
# Remove misleading repeated wording from historical answers where straightforward.
t=t.replace('Gate arah (C2), komponen paling baru, tidak meningkatkan transfer.', 'Efek gate arah berbeda menurut classifier; lihat klarifikasi terbaru di bawah.')
t=t.replace('A: LogReg mentransfer buruk (RQ5), jadi rata-rata probabilitas ikut turun.', 'A: Ensemble penuh memiliki F1 lebih rendah pada target VAL arah sulit. LogReg juga mentransfer buruk pada RQ5, tetapi perbandingan ini tidak mengisolasi kontribusi setiap anggota.')
p.write_text(t,encoding='utf-8')
print('Editorial clarification written; generated numbers and experimental modules untouched.')
