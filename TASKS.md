## Tabel utama + baseline pooled — 2 Desember 2026 (D-47)

- [x] D-47 dicatat sebelum run (eksploratif, FIT/VAL saja, TEST v1 tidak dibuka).
- [x] `extensions/pooled.py` + `notebooks/run_pooled.py`: RF/LightGBM 37 fitur pada FIT EBBU+HP, ambang pooled VAL; artefak `artifacts/extensions/pooled/`.
- [x] `build_review_macros.py`: tab_main (F1_norm, FPR @F1-max, baris semua-phishing), baris pooled di tab_dagafs, makro rvNorm/rvMcc/rvFpr/rvPool.
- [x] Paper 10 halaman isi + referensi; 0 overfull; unit test 66 lulus; freeze 069912e332d7.
- [x] Slide (RQ1, RQ6, Conclusion; 22 halaman, 0 overfull) dan notebook (Step 8.5b, 11.5b, ringkasan 12.1/12.6; 75/75 sel lulus) diperbarui.
- [ ] Belum: abstrak belum memuat hasil pooled; bukan konfirmatori.

# TASKS / evidence log

## Perbaikan hasil review paper, notebook, slide — 1 Desember 2026 (D-46)

**Selesai untuk temuan teknis.** Dikoreksi: arah ablasi RQ5 (ALL − no-HTTPS);
penjelasan error subdomain HP→EBBU; urutan top domain/attrition, pembulatan
latensi dan kontras, format residual serta dua pengukuran waktu di notebook.
Ditambahkan sebagai analisis **post-hoc deskriptif**: pertukaran satu fitur
STABLE-PI/MEAN-PI, pembanding "semua phishing", ketimpangan ukuran domain
antarpartisi, catatan noise latensi, fitur SHAP teratas dan efek gate.
Generator angka: `notebooks/build_review_macros.py`. Tabel posisi dua paper
(dulu Table I) dihapus agar laporan tetap **10 halaman isi + 1 halaman
referensi**, 0 Overfull/undefined; slide **22 halaman**, 0 Overfull.
Notebook **73/73 sel lulus**, freeze valid, 55/55 keluaran terlindungi identik.
`python -m pytest -q`: **87 passed in 637.81s**; sesudahnya hanya pembulatan
tampilan `nbviz.contrast_frame` yang berubah, `tests/unit`: **66 passed**.
Tidak ada fitting, evaluasi ulang, atau pembacaan label TEST individual.
**Belum:** nama/afiliasi/email anggota pertama, keputusan judul DA-GAFS dan
sitasi fondasi (RF/LightGBM/SHAP/EBBU) bersama pembimbing, commit anggota kedua.

## Notebook editorial flow — 29 November 2026 (D-45)

**Selesai.** Pembukaan/transisi diringkas; Part 8 lama dipisah menjadi hasil
utama (8), SHAP koreksi (9), diagnostik RQ5 (10), DA-GAFS (11), dan ringkasan
per RQ (12). Setiap step memiliki penjelasan singkat dan cell kode berikutnya;
18 callout berulang diganti narasi langsung. Status R2/HP, VAL-versus-TEST,
query gate, post-hoc subset, timing ekstraksi dan ringkasan gate diperbaiki.
Riwayat audit tetap tersedia dalam details tertutup dan dokumen pendamping.
Markdown turun dari 3.528 menjadi 3.154 kata; kode naik 66→71 cell karena enam
ringkasan RQ kini dipisah, bukan penambahan eksperimen. Seluruh **71/71 cell
lulus**, nol error; hash bukti eksekusi cocok. **85 berkas keluaran terlindungi
dan 133 entri freeze tetap valid**. Preview HTML lokal diperiksa visual dan
catatan audit terverifikasi tersembunyi saat tertutup. Generator notebook
historis diberi guard agar tidak menimpa versi pengumpulan.
Full `python -m pytest -q`: **87 passed in 375.66s (0:06:15)**, exit code 0.
Bukti `artifacts/notebook_editorial_20261129/latest.json` dan direktori run
yang ditunjuk; rincian `docs/audit/notebook_editorial_revision_2026-11-29.md`.

## Revisi final sesuai lingkup dua paper/dua dataset — 29 November 2026 (D-44)

**Selesai untuk revisi yang diminta.** Pengguna menegaskan dua paper utama
R15/R2 dan dua dataset EBBU-2017/HP; tidak perlu sepuluh paper atau dataset
ketiga. Tidak ada penambahan model/fit/eksperimen atau perubahan angka.
ALL/MEAN-PI kini diberi peran baseline yang eksplisit. Discussion dan slide
menjelaskan F1 URL-weighted versus domain-balanced serta recall pada operating
point rendah-FPR menggunakan macro yang sudah ada. Tabel error analysis tetap
dipertahankan; future work dibatasi pada analisis dua koleksi yang ada.
Laporan **10 halaman isi + 1 halaman khusus referensi**, slide 22; kompilasi
dan inspeksi visual selesai, nol Overfull/undefined. Notebook dieksekusi ulang:
**66/66 sel lulus**, nol error dan hash bukti eksekusi cocok.
Seluruh **133 entri freeze**, **55 keluaran terlindungi**, serta **30 berkas
hasil generator naskah aktif** tetap valid/identik. Full `python -m pytest -q`:
**87 passed in 340.17s (0:05:40)**, exit code 0.
Rincian: `docs/audit/two_dataset_final_revision_2026-11-29.md` dan bukti
`artifacts/two_dataset_final_20261129/`. Paket/pekerjaan administratif:
`docs/submission_checklist.md`. Identitas anggota pertama, kontribusi autentik
anggota kedua, akses repo/LMS dan durasi presentasi belum dinyatakan selesai;
gate publikasi historis tetap terpisah. Tidak membaca label individual TEST
atau membuka URL dataset pada revisi ini.

| Milestone | Status | Evidence |
|---|---|---|
| M0 Literature & data feasibility | **Current primary full texts reviewed; HP encoding crossvalidated** | `docs/literature/gap_matrix.csv` (R1–R5, R15); pinned raw counts/hashes preserved. R15 (2022) / R2 (2024) full texts reviewed. All six HP Table 1 class counts match the original CSV splits under 0 benign / 1 phishing only; no author-written codebook or row-level label verification claimed. D-37 and `docs/literature/r2_fulltext_review.md`. Dataset redistribution licence remains unclear. |
| M1 Foundation | Done | package, configs, schemas, offline parser + PSL; U01–U03 pass |
| M2 Data protocol | Done | `audit.json` (reconciles = true, 0 cross-source group intersection), `prepare.json`; AC01–AC03 |
| M3 Models & selection | Done | `artifacts/dev/{A,B}`; I01, I03 pass; outer CV in `outer_cv.csv` |
| M4 Freeze | see `artifacts/freeze.json` | signed by agent on user instruction (D-14) |
| M5 Final evaluation | see `artifacts/eval/metrics.json` | single batch; I06 recompute check in `artifacts/analysis/checks.json` |
| M6 Analysis & manuscript | see `manuscript/` | macros/provenance in `manuscript/generated/` |
| Notebook audit (2026-11-16) | **Done; SHAP scientific limitation remains** | 48/48 code cells executed, zero error outputs; `artifacts/notebook_audit/execution.json`. Freeze, evaluation, analysis and generated manuscript outputs unchanged during execution. Saved SHAP recovery verified against 24 NPZ arrays; D-22–D-25 and `artifacts/analysis/recovery.json`. |
| Two-primary-paper positioning (2026-11-16) | **Done; primary full-text/recency and SHAP limitations remain explicit** | D-26–D-28; `docs/project_positioning.md`; Introduction/Related Work/Discussion clarify gap and bounded empirical contributions. IEEE journal PDF: 8 pages, no unresolved citations/macros or overfull boxes. Notebook 48/48 cells passed; `python -m pytest -q`: 64 passed in 346.91 s. Evidence: `artifacts/editorial_revision_20261116/checks.json`. |
| Primary-paper recency correction (2026-11-16) | Historical editorial cycle, superseded by D-33 | R2 (2024) + R5 (2026) was the temporary D-29–D-30 pair. The subsequent PRD v1.1 and R15 assessment led to the current R15/R2 pair; R5 remains adjacent work. No scientific protocol changes. |
| R15 candidate assessment (2026-11-16) | **Done; migration completed in the next cycle** | Institutional PDF and Crossref checked; publication 2022-04-18 meets five-year window. RF/LightGBM participation and LR/TF-IDF best-result caveat verified. R15 + R2 support an application study, not an exact replication. `docs/literature/r15_assessment.md`, D-31–D-33. Earlier pytest: 64 passed in 400.90 s; preserved evidence in `artifacts/literature_candidate_2022/`. |
| Publication audit cycles (2026-11-16) | **Engineering checks passed; submission NOT ready** | D-33–D-35; R15/R2 migration, bounded claims and CLI preservation guards. Independent audit: 36 bundles, 877,176 saved probabilities, 108 source-VAL thresholds, 216 aggregate metric rows, 120 summary rows and four matched-k contrasts. All 55 protected output hashes and the freeze remain unchanged. Shadow reporting byte-matches numeric manuscript files. Notebook 48/48 code cells, zero errors; full pytest 71 passed in 356.55 s; subsequent unit checks 50 passed. PDF eight pages, citations/macros resolved, visually checked. `artifacts/publication_audit/submission_status.json` explicitly remains false; scientific and author/release items below remain open. |
| Isolated-environment verification (2026-11-16) | **Passed for install, unit tests, saved inference and notebook** | New Windows/Python 3.10 venv from scoped research/audit snapshots; editable install and pip check pass. 50 unit tests pass in 0.91 s; complete 36-bundle score/108-threshold audit passes; all 48 notebook code cells pass using the venv's isolated kernel. Logs/reports in `artifacts/publication_audit/clean_*`, runtime in the latest audit cycle, dependency evidence in `dependency_snapshot.json`. Frozen lockfile and protected results unchanged. No fresh full-training or cross-OS reproducibility claim. |
| Scientific corrections (2026-11-16; D-36–D-38) | **Four findings addressed; corrected SHAP explicitly exploratory** | RF float32 input/threshold representation corrected with strict actual-classifier checks. Independently verified 24 arrays / 12,000 explanation rows; max residual 2.95e-8 at unchanged 1e-6 tolerance. Active correction analysis is label-free; legacy v1 remains blocked/archived. HP mapping verified against original PDF Table 1; R2 full 14-page review complete. Notebook 48/48 code cells executed using isolated kernel. Full `python -m pytest -q`: **77 passed in 383.43 s**, `artifacts/publication_corrections/pytest.log`. Corrected manuscript is eight pages, `manuscript/corrected/main.pdf`; non-SHAP empirical numbers and all 55 protected v1 files remain unchanged. `checks.json`, `access_check.json`, `submission_check.log` document scope and remaining author/release items. |
| Assignment alignment & RQ5 extensions (2026-11-16; D-40) | **Done; author names and second-member commits pending** | Exploratory E1–E4 on FIT/VAL only (`python -m phishresearch.cli extend`, `src/phishresearch/extensions/`): LogReg and HTTPS-rule baselines, no-HTTPS ablation, Cohen's-d EDA, slice error analysis with defanged fixed-rule examples; target VAL reproduces target TEST. Bug fixed: largest-group name was alphabetical (`reporting.py`/`nbviz.py`), now wikipedia.org / za.com. Corrected manuscript retitled *Do Stable Features Transfer?*, category line, RQ5, Discussion reflection, separate Future Work, dataset links; 9 content pages + references, no overfull boxes. Notebook 57/57 code cells passed (`artifacts/notebook_audit/execution.json`). Slides `slides/slides.pdf` (17 frames). Defense notes `docs/defense_qa.md`. `python -m pytest -q`: **83 passed in 435.43 s** (`artifacts/extensions/pytest.log`); freeze verified, all 55 protected v1 files unchanged. |
| Progress audit and prose revision (2026-11-26/27) | **Done; author names and second-member commits pending** | `docs/audit/progress_audit_2026-11-26.{tex,pdf}`: project story, primary papers, datasets, six-stage progress, presentation readiness, audit (freeze valid, 55/55 protected outputs unchanged, RQ5/RQ6 tables regenerate identically). Prose-only revision of `manuscript/corrected/sections/*.tex` and `slides/slides.tex` (filler, formulaic contrasts, two causal phrasings in the error analysis softened to "consistent with"); no number, table, method or claim changed. Manuscript 10 pages incl. references, slides 22; 0 overfull, 0 undefined. `python -m pytest -q`: 87 passed in 510.86 s. Typography (2026-11-27): one Times family in paper and slides (newtxmath; `\texttt`/URLs in the body font); figures re-rendered in Times New Roman/STIX by calling the unchanged report functions with only the serif font list and mathtext font set, after all 20 regenerated tables/macros compared identical to `manuscript/corrected/generated`. Section IV renamed "Experiments and Results"; member 2 (Mosa Ebrahemi) added. Claim check (2026-11-29, FIT/VAL and saved results only): corrected three factual errors (HTTPS "one of the few shared cues" → only shared cue with a large effect, 11/14 share sign; EBBU benign "lack www" → EBBU phishing mostly lacks a subdomain, 16.7% vs 61.4% on FIT; FP slice no longer attributed to the subdomain reversal), stated budgets where XS-I (12) is compared with the smaller source-only subset, added directions and post-hoc labels, removed hand-typed k values. |
| DA-GAFS, supervisor's five components (2026-11-16; D-41, D-42) | **Done (exploratory); author names and second-member commits pending** | `python -m phishresearch.cli dagafs`, `src/phishresearch/extensions/dagafs.py`: C1 cross-source stability, C2 directional consistency (rank-biserial, bootstrap sign stability), C3 unified score with XS-I/XS-IS ablations, C4 Pareto budget (cross-source FIT AP vs measured extraction cost), C5 cost-aware ensemble; FIT/VAL only, freeze verified before and after. Cited runs (CLI, current code hashes): `artifacts/extensions/dagafs/run_20261116T114100735204Z_67293905` (k*=35, conflicts F22/F23) and post-hoc `artifacts/extensions/dagafs_posthoc/run_20261116T114807577041Z_c0a6a4a3` (XS-I k=12); earlier runs `run_20261116T110821476166Z_4fa2a65e` / `run_20261116T111807524779Z_c0487159` kept, identical except timing. Manuscript retitled *DA-GAFS*, RQ6 section, 10 content pages + references, no overfull boxes; slides 22 frames; notebook 66/66 code cells passed. `python -m pytest -q`: **87 passed in 511.35 s** (`artifacts/extensions/dagafs/pytest.log`); freeze verified. |

## Test suite

Audit manuskrip 27 November 2026 tercatat di [review DA-GAFS](docs/audit/manuscript_review_2026-11-27.md).
Putusan **revisi mayor sebelum submit**. Audit baru memvalidasi 133 entri freeze dan 55 keluaran terlindungi,
877.176 skor, 108 ambang source VAL, 17 berkas LaTeX hasil generator, dan replay LightGBM RQ6
HP → EBBU pada FIT/VAL. Seluruh 66 sel notebook dijalankan melalui salinan audit. PDF aktif diperiksa
secara visual pada 10 halaman. `python -m pytest -q` menghasilkan **87 passed in 375.39s**.
`notebooks/check_submission.py` masih berhenti pada aturan provenance macro dari versi lama.
Audit numerik tersedia di `artifacts/publication_audit/cycle_20261127T051509077448Z.json`.

GitHub release preparation (2026-11-16, D-39): **77 passed in 583.33 s** using
`python -m pytest -q`; output preserved in `artifacts/github_release/pytest.log`.
Private repository: `Athraynmhd/phishing-url-generalization`. Credentials scan covers
candidate files and the branch history; no actionable hits (reserved parser fixture
userinfo is documented separately). Dataset/model/SHAP-array/full-text exclusions and
selected result inclusions were checked. Frozen v1 hashes remain valid; staged file
bytes match local files through `.gitattributes`. Evidence: `preflight.json` and
`validation.json` in `artifacts/github_release/`. Complete local artifacts are required
for notebook re-execution; the README states the clone's distribution scope.

`python -m pytest -q` → 61 passed (pre-freeze run, `artifacts/pytest_prefreeze.log`).

Audit 2026-11-16: `python -m pytest -q` → **61 passed in 393.19 s**;
new presentation guards separately: `python -m pytest -q tests/unit/test_notebook_safety.py`
→ **3 passed**. These cover rejection of mismatched/tampered saved predictions without label reads,
preservation of partial runs, and notebook restrictions on research execution/label-bearing reads.
`artifacts/notebook_audit/project_checks.json`: project files inventoried, 33 Python files syntax-checked,
39 Python/config/schema/notebook files validated, 8/8 raw-file hashes match the acquisition manifest.

Two-primary-paper editorial revision: `python -m pytest -q` → **64 passed in 346.91 s**
(includes the three notebook-safety guards). IEEE journal PDF and notebook were rebuilt;
freeze and all saved research/generated numeric outputs remain byte-identical. The literature
matrix retains R1–R5; an existing unquoted-comma issue in R5 was corrected and all rows verified
against the 22-field header. Neither a larger literature survey nor a new experiment was claimed.

## Remaining author/release items and scientific boundaries
1. Author/affiliation/email are explicitly deferred by the user. Venue, release URL/DOI and owner-selected code licence remain pending; do not invent them. Dataset redistribution rights remain unclear.
2. Current primary papers: **R15 Sánchez-Paniagua 2022 + R2 Rashid 2024** (D-33/D-37). Both satisfy the five-year maximum as of 2026-11-16; R15 is outside the preferred three-year window. Both full texts are reviewed. Two primary papers and complete review do not establish global novelty by themselves.
3. Corrected SHAP is **post-hoc/exploratory**, validated on the same saved cohorts; no independent new holdout is claimed. The original four failing outputs and frozen legacy loader deviation remain in the historical audit trail. Corrected analysis does not read individual TEST labels. Future confirmatory extensions require a new protocol and holdout.
4. HP numeric encoding is uniquely crossvalidated against all six primary-paper counts, but a verbatim author codebook and per-URL label correctness are not claimed. Historical R1 and algorithm sources remain internal provenance.

Latest audit evidence and the distinction between engineering success and submission readiness:
`docs/publication_readiness.md`, `docs/claim_evidence.csv`, `docs/protocol_v2_corrections.md`,
and `artifacts/publication_corrections/`. Latest full-suite output: **77 passed in 383.43 s**.
Earlier audit logs remain preserved under `artifacts/publication_audit/`; they describe prior
states and are not the current list of open findings.

## Cross-check pengumpulan tugas — 29 November 2026

**Audit selesai; paket belum siap dikumpulkan.** Lihat
[checklist pengumpulan](docs/audit/submission_review_2026-11-29.md).
`python -m pytest -q`: **87 passed in 392.55s (0:06:32)**, exit code 0.
Audit numerik baru: `artifacts/publication_audit/cycle_20261129T062543405541Z.json`
(36 bundle, 877.176 skor, 108 ambang VAL); 133 entri freeze dan 55 keluaran
terlindungi cocok. Notebook tersimpan 66/66 sel, nol error, tetapi hash bukti
eksekusi lama tidak cocok. `notebooks/check_submission.py` masih gagal pada
provenance macro `topGroupA`, `topGroupB`, `shapAddErr`.
Identitas anggota pertama/afiliasi/email, kontribusi commit anggota kedua,
pembatasan klaim C1/C2 dan XS-I, kalimat akses target di slide, keterbacaan tabel,
dan sinkronisasi versi final masih perlu dibereskan. PDF berubah oleh proses lain
selama audit: snapshot akhir 11 halaman (referensi mulai halaman 10), slide 22 halaman.
Bukti snapshot dan pemeriksaan: `artifacts/submission_review_20261129/`.
Audit tidak mengedit naskah/slides/notebook/angka; tidak mendeserialisasi label
individual TEST atau membuka URL dataset. Notebook tidak dieksekusi ulang pada audit ini.

## Revisi kejelasan ilmiah — 29 November 2026 (D-43)

**Selesai untuk lingkup editorial yang diminta pengguna.**
[Catatan revisi](docs/audit/clarity_revision_2026-11-29.md): asal koleksi EBBU/HP
dipisahkan dari repo/commit dan peran paper utama; detail C1–C5 mengikuti kode;
gate dijelaskan sebagai ranking, C1 dibedakan dari XS-I, efek classifier campuran,
batas biaya dan klaim kausal diperjelas. Abstract/Introduction/Methods/Results/
Discussion/Conclusion, slide, notebook dan defense diselaraskan; angka generator,
model, split dan config tidak diubah. Laporan kembali **10 halaman termasuk
referensi**, slide 22; kompilasi dan pemeriksaan visual selesai, tanpa Overfull
atau referensi tak terselesaikan. Bukti `artifacts/clarity_revision_20261129/`.
Notebook dijalankan ulang: **66/66 sel, nol error**, hash bukti eksekusi cocok
dengan versi sekarang; 133 entri freeze dan 55 keluaran terlindungi tetap valid.
`python -m pytest -q`: **87 passed in 399.73s (0:06:39)**, exit code 0.
Identitas/kontribusi tim dan gate provenance submission lama tetap terpisah
sebagai pekerjaan terbuka; revisi ini tidak menyatakan siap submit keseluruhan.
