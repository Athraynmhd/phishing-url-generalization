from pathlib import Path

root = Path(__file__).resolve().parents[2]
p = root / 'docs/defense_qa.md'
t = p.read_text(encoding='utf-8')
a=t.index('   - Tetapi gate arah'); b=t.index('\n## 2.',a)
t=t[:a]+'''   - Gate menurunkan ranking konflik, tetapi F23 masuk kembali di subset DA-GAFS 35 fitur. Kontras matched-k HP→EBBU negatif untuk RF dan positif untuk LightGBM; hasilnya campuran.
   - XS-I berbasis pooled importance memilih 12 fitur pada aturan C4. Hasil post-hoc lebih baik daripada STABLE-PI arah HP→EBBU, tetapi budget dan akses label juga berubah. Ini bukan bukti manfaat C1, dan terhadap ALL hasilnya positif untuk RF serta negatif untuk LightGBM.
   - C5 memilih LightGBM tunggal pada FIT. Delta F1 ensemble penuh minus LightGBM pada target VAL HP→EBBU adalah −0,031; kontribusi kausal setiap anggota tidak diisolasi.
'''+t[b:]
a=t.index('Detektor URL murah'); b=t.index('\n---',a)
t=t[:a]+'''Kami menguji RF dan LightGBM pada dua dataset historis dengan domain terpisah. Tahap beku memakai source FIT untuk fitting dan seleksi, source VAL untuk threshold, lalu TEST untuk transfer dua arah. Stabilitas importance membantu dibanding mean ranking pada budget sama di satu arah, tetapi subset tetap tertinggal dari ALL. Tahap eksploratif DA-GAFS memakai label FIT kedua koleksi untuk memilih fitur dan kombinasi, lalu menguji target VAL. Gate hanya menurunkan ranking, dan efeknya berbeda menurut classifier. Ablation pooled-importance XS-I menghasilkan subset 12 fitur dengan hasil post-hoc yang menjanjikan, tetapi manfaat C1 belum terisolasi. Rasio biaya mencakup parsing dan ekstraksi, bukan seluruh latensi deteksi. Kami melaporkan hasil campuran ini tanpa mengklaim mekanisme kausal atau generalisasi ke koleksi ketiga yang belum diuji.
'''+t[b:]
a=t.index('**Q: Gate arah malah'); b=t.index('**Q: Evaluasi subset',a)
t=t[:a]+'''**Q: Apakah gate arah membantu atau gagal?**
A: Efeknya berbeda menurut classifier. Kontras matched-k HP→EBBU adalah −0,007 untuk RF dan +0,006 untuk LightGBM. Gate menurunkan skor/ranking; fitur konflik tidak dilarang masuk. F23 masuk kembali pada prefix final 35 fitur. Prefix berubah dalam banyak fitur, sehingga hasilnya tidak membuktikan efek tunggal F23 atau interaksi fitur.

**Q: Kalau DA-GAFS dekat ALL, apa kontribusinya?**
A: Protokol dan ablation memperlihatkan batas seleksi: C1 tidak teridentifikasi pada budget 35 karena XS-I/XS-IS identik; gate memberi hasil campuran; aturan biaya memilih budget berbeda menurut ranking; dan FIT memilih LightGBM tunggal. XS-I 12 fitur adalah temuan post-hoc, bukan kemenangan seluruh komponen DA-GAFS.

'''+t[b:]
t=t.replace('Kami membuktikan VAL target mereproduksi TEST', 'Hasil VAL target mendekati TEST pada dua contoh yang dilaporkan; itu pemeriksaan deskriptif, bukan validasi independen baru')
t=t.replace('F1 di target VAL mereproduksi F1 di target TEST', 'F1 di target VAL mendekati F1 di target TEST pada contoh berikut; kemiripan ini bukan bukti replikasi independen')
t=t.replace('pada k*=35 ablation matched-k identik dengan ALL', 'pada k*=35 XS-I dan XS-IS memilih set yang sama dan konfigurasi ini dekat ALL')
t=t.replace('Pareto front akurasi lintas sumber vs biaya ekstraksi', 'kurva AP lintas sumber vs biaya parsing+ekstraksi')
t=t.replace('dari yang terbaik, sama dengan aturan budget v1', 'dari AP terbaik setiap ranking, dengan toleransi yang sama seperti budget v1')
t=t.replace('- Jika jawaban lama di dokumen ini bertentangan dengan klarifikasi tersebut, gunakan klarifikasi ini dan naskah terbaru.\n','')
p.write_text(t,encoding='utf-8')
p=root/'docs/decisions.md'
with p.open('a',encoding='utf-8') as f:
    f.write('\n| D-43 | Klarifikasi editorial 29 November 2026 atas instruksi pengguna: bedakan asal koleksi dan asal file, peran paper utama, akses label v1 vs RQ6, C1 vs pooled importance XS-I, gate sebagai ranking, efek classifier yang campuran, serta lingkup biaya/ketidakpastian. | PDF R2 §4.2–4.3 yang sudah tersedia, kode dan artefak FIT/VAL tersimpan; audit pengumpulan 29 November. | Tidak mengubah protokol, fitur, model, split, config, macro atau angka eksperimen. Bukan preregistrasi baru; tidak membuka TEST. Naskah, slide dan catatan defense diselaraskan; tanggal koleksi yang tidak terbukti tetap dinyatakan tidak diketahui. |\n')
print('Defense answers and D-43 updated.')
