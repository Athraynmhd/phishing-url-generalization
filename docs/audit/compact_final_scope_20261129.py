from pathlib import Path
root=Path(__file__).resolve().parents[2]
p=root/'manuscript/corrected/sections/conclusion.tex'
t=p.read_text(encoding='utf-8'); a=t.index('\n',t.index('\\section{Conclusion}')); b=t.index('\\section*{Data and Code Availability}')
t=t[:a]+r'''
On the curated EBBU/HP benchmark, frozen source-only LightGBM ALL transfers with F1 \res{F1ABLGBMALL} from EBBU to HP and \res{F1BALGBMALL} in reverse (RQ1). STABLE-PI improves over MEAN-PI at matched budget in the harder direction, but remains below ALL; cost benefits depend on execution setting (RQ2--RQ3). Domain-balanced outcomes and low-FPR recall qualify the URL-weighted F1 story. Corrected SHAP is numerically validated and exploratory, while FIT/VAL error slices remain descriptive (RQ4--RQ5). DA-GAFS uses labelled FIT of both collections and retains \res{gK}/37 features, including F23. Its gate effects differ by classifier, and C1 is unidentified at matched budget. The post-hoc XS-I ablation retains \res{hKI} features at \res{hRelI} of ALL's parsing-and-extraction time; HP-to-EBBU VAL F1 differences from ALL are \res{gDRIALB} for RF and \res{gDLIALB} for LightGBM. Comparisons with STABLE-PI change budget and label access. FIT selects LightGBM alone (RQ6). The contribution is an auditable two-dataset empirical comparison with mixed results; it establishes neither universal selector superiority nor an improvement over UDA.

'''+t[b:];p.write_text(t,encoding='utf-8')
p=root/'docs/project_positioning.md';t=p.read_text(encoding='utf-8')
t=t.replace('PDF koreksi 8 halaman termasuk referensi; angka melalui generated/macros.tex dalam bundle koreksi', 'PDF aktif dibangun di `manuscript/corrected/`; jumlah halaman final diperiksa pada audit terbaru; angka melalui berkas macro hasil generator')
t=t.replace('Identitas/tautan belum tersedia; tidak dibuat fiktif', 'Mosa Ebrahemi sudah tercantum; identitas anggota pertama masih placeholder. Tautan repo tersedia pada README; kontribusi kedua anggota harus dapat diperiksa')
t=t.replace('Urutan presentasi disarankan di bawah; berkas slides dan pelaksanaan presentasi belum diverifikasi', '`slides/slides.pdf` tersedia (22 slide); materi diperiksa, durasi latihan/pelaksanaan belum diverifikasi')
p.write_text(t,encoding='utf-8')
print('Conclusion shortened without altering results; deliverable pointers updated.')
