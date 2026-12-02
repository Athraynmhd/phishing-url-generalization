# Acuan pengumpulan terbaru — 29 November 2026

Ketentuan final: **dua paper utama dan dua dataset (EBBU-2017/HP)**. Tidak perlu
sepuluh paper atau dataset ketiga. Referensi tambahan adalah pendukung, bukan
paper utama tambahan. Tidak menguji koleksi di luar EBBU/HP merupakan batas
klaim, bukan kegagalan memenuhi jumlah dataset.

# Persiapan diskusi dengan pembimbing

Judul: **Asymmetric Transfer, Reversed Cues and the Limits of DA-GAFS Feature Selection for Cross-Source Phishing URL Detection**
Kategori: General Machine Learning (application project)

Angka di dokumen ini disalin dari `manuscript/corrected/generated/macros.tex`, `ext_macros.tex` dan `dagafs_macros.tex`
(run `artifacts/extensions/latest.json`, `artifacts/extensions/dagafs/latest.json`, `artifacts/extensions/dagafs_posthoc/latest.json`). Jika data atau analisis berubah, angka diperbarui dari
file tersebut, bukan diketik ulang di naskah.

---

## 1. Inti proyek dalam satu kalimat

> Jika detektor URL phishing dilatih pada satu dataset lalu dipakai pada dataset lain **tanpa data target sama sekali**,
> apakah memilih fitur yang *stabil* lebih tahan dibanding memilih fitur yang *rata-rata paling penting* pada jumlah fitur
> yang sama, dan berapa harga kompresi itu?

**Jawaban singkat yang dibawa ke ruang diskusi:**
1. Transfer **tidak simetris**: EBBU→HP F1 0,922 (LightGBM), tetapi HP→EBBU hanya 0,739–0,790.
2. STABLE-PI mengalahkan MEAN-PI pada k yang sama **hanya di arah sulit** (+0,059 RF, +0,077 LightGBM; CI tidak memuat 0).
   Di arah lain efeknya netral.
3. **Tidak ada subset** yang menyamai 37 fitur lintas dataset. Penghematan latensi juga kecil.
4. **Mengapa** (RQ5, hanya VAL): satu aturan "bukan HTTPS ⇒ phishing" saja sudah mencapai F1 0,874 di HP. Selain itu,
   3 dari 14 fitur **berbalik arah** antar dataset (jumlah label host, jumlah subdomain, keberadaan query).
   Stabilitas yang diukur di dalam *satu* sumber tidak bisa mendeteksi pembalikan semacam ini.
5. **DA-GAFS** (RQ6, arahan pembimbing: 5 komponen C1–C5; hanya FIT/VAL, memakai label FIT kedua koleksi untuk seleksi):
   - C2 menemukan 2 pembalikan yang robust (`host_label_count` r −0,31/+0,65; `subdomain_label_count` r −0,44/+0,66;
     tanda bertahan di 100% replikasi bootstrap).
   - Gate menurunkan ranking konflik, tetapi F23 masuk kembali di subset DA-GAFS 35 fitur. Kontras matched-k HP→EBBU negatif untuk RF dan positif untuk LightGBM; hasilnya campuran.
   - XS-I berbasis pooled importance memilih 12 fitur pada aturan C4. Hasil post-hoc lebih baik daripada STABLE-PI arah HP→EBBU, tetapi budget dan akses label juga berubah. Ini bukan bukti manfaat C1, dan terhadap ALL hasilnya positif untuk RF serta negatif untuk LightGBM.
   - C5 memilih LightGBM tunggal pada FIT. Delta F1 ensemble penuh minus LightGBM pada target VAL HP→EBBU adalah −0,031; kontribusi kausal setiap anggota tidak diisolasi.

## 2. Pitch 60 detik

Kami menguji RF dan LightGBM pada dua dataset historis dengan domain terpisah. Tahap beku memakai source FIT untuk fitting dan seleksi, source VAL untuk threshold, lalu TEST untuk transfer dua arah. Stabilitas importance membantu dibanding mean ranking pada budget sama di satu arah, tetapi subset tetap tertinggal dari ALL. Tahap eksploratif DA-GAFS memakai label FIT kedua koleksi untuk memilih fitur dan kombinasi, lalu menguji target VAL. Gate hanya menurunkan ranking, dan efeknya berbeda menurut classifier. Ablation pooled-importance XS-I menghasilkan subset 12 fitur dengan hasil post-hoc yang menjanjikan, tetapi manfaat C1 belum terisolasi. Rasio biaya mencakup parsing dan ekstraksi, bukan seluruh latensi deteksi. Kami melaporkan hasil campuran ini tanpa mengklaim mekanisme kausal atau generalisasi ke koleksi ketiga yang belum diuji.

---

## 3. Pertanyaan yang mungkin diajukan, dan jawabannya

### A. Novelty dan posisi

**Q: Apa yang baru? Cross-dataset phishing kan sudah diteliti (Rashid 2024).**
Benar, dan naskah menyatakannya secara eksplisit. Yang kami uji berbeda:
(i) batasan **source-only penuh** (UDA Rashid memakai data target tanpa label);
(ii) perbandingan **matched-k** antara aturan ranking stabil vs rata-rata dari bukti PI yang sama;
(iii) split **domain-disjoint dua arah** (Rashid memakai split URL acak, sudah dicek di full text);
(iv) penjelasan mekanistis mengapa seleksi dari satu sumber gagal, yaitu cue yang berbalik arah.
Kami **tidak** mengklaim algoritme baru atau mengalahkan UDA.

**Q: Kalau hasilnya STABLE-PI tetap kalah dari ALL, apa gunanya?**
Itu hasil negatif yang informatif. Praktisi sering memangkas fitur untuk efisiensi dan mengira seleksi berbasis
stabilitas "aman" untuk generalisasi. Kami menunjukkan batasnya: stabilitas di dalam satu sumber hanya mengurangi
kerugian, tidak menghilangkannya. RQ5 juga menjelaskan alasannya. Itulah insight yang diminta kriteria tugas
("convey novel insight about the problem").

**Q: Ini application project atau algorithmic?**
Application/empirical project (dinyatakan di naskah dan di bawah judul). STABLE-PI adalah aturan ranking eksplisit,
bukan algoritme learning baru.

### B. Data dan desain eksperimen

**Q: Kenapa EBBU dan HP? Datanya lama.**
Keduanya publik, berlabel, dipakai di paper utama (EBBU di Sánchez-Paniagua 2022; HP di Rashid 2024), dan berbeda
proses koleksi, sehingga cocok untuk menguji transfer. Keterbatasan usia data diakui di Threats to Validity, dan
justru terlihat di temuan HTTPS.

**Q: Kenapa harus split per domain? Bukankah split acak biasa sudah cukup?**
Dengan split acak, URL dari domain yang sama bisa muncul di train dan test, sehingga model menghafal domain.
Kami juga membuang 692 domain yang muncul di kedua dataset, agar transfer yang diukur bukan sekadar
"domain yang sudah pernah dilihat".

**Q: Pembuangan domain bersama itu memakai identitas data target. Bukankah itu bocor?**
Purge hanya memakai *identitas domain* untuk kurasi benchmark, tidak pernah untuk training, seleksi, atau threshold.
Naskah menyebut ini secara eksplisit ("source-only describes learning and calibration, not target-blind acquisition").

**Q: Kenapa hanya RF dan LightGBM? Kenapa tidak deep learning?**
Fokus kami detektor ringan dengan fitur leksikal dan biaya terukur, dan keduanya dievaluasi di paper utama 2022.
Tugas meminta baseline dari materi kuliah, jadi kami menambahkan **Logistic Regression** dan aturan satu fitur
(RQ5). Deep learning di luar cakupan dan disebut sebagai batas.

**Q: Mana baseline-nya?**
Ada tiga:
(1) **ALL 37 fitur** sebagai pembanding seleksi;
(2) **Logistic Regression** (log1p + standardisasi, C=1, tanpa tuning);
(3) aturan **"bukan HTTPS ⇒ phishing"** tanpa training.
Hasilnya, LogReg kuat di dalam sumber (F1 0,871 / 0,929), tetapi EBBU→HP runtuh ke 0,275 walaupun AUC-nya 0,847.
Artinya peringkat skornya masih bisa dipakai, tetapi threshold dari sumber tidak.

**Q: Hyper-parameter tidak di-tuning?**
Sengaja ditetapkan di awal agar perbedaan yang terlihat berasal dari seleksi fitur, bukan dari tuning. Ini juga
mencegah pemakaian data target untuk tuning. Keterbatasannya diakui.

### C. Statistik dan validitas

**Q: Hanya 3 seed, kok berani klaim?**
Kami tidak memakai uji t dengan 3 seed. Ketidakpastian diukur dengan **paired domain-cluster bootstrap**
(2.000 replikasi, domain sebagai unit, sampel identik untuk kedua lengan). Kami juga menyatakan bahwa CI ini
kondisional pada model yang sudah dilatih dan tidak mencakup variasi training. Tidak ada klaim signifikansi familywise.

**Q: Kenapa F1, bukan akurasi?**
F1 kelas phishing ditetapkan sebagai outcome primer sebelum evaluasi. AP, AUC, MCC, dan balanced accuracy juga
dilaporkan. Akurasi menyesatkan bila prevalensi berbeda antar dataset.

**Q: EBBU→HP justru lebih tinggi dari EBBU→EBBU. Bukankah itu aneh?**
Aneh, dan itu temuan. RQ5 menjelaskannya:
- HP lebih "mudah" dipisahkan oleh cue sederhana. Aturan HTTPS saja sudah mencapai F1 0,874.
- Model EBBU masih meleset di HP pada phishing berbasis HTTPS: 57,4% phishing HTTPS terlewat, padahal phishing
  non-HTTPS hanya 1,6%.

**Q: Bagaimana Anda tahu tidak mengintip TEST?**
- Loader development menolak partisi TEST.
- Label TEST disimpan terpisah dan hanya dibaca oleh evaluator.
- Freeze meng-hash kode, data, split, dan model sebelum TEST dibuka.
- Analisis RQ5 hanya memakai FIT/VAL, dan ada tes otomatis yang gagal bila ekstensi menyentuh vault TEST.

**Q: Analisis tambahan dibuat setelah melihat hasil. Bukankah itu p-hacking?**
Kami menyatakannya terbuka sebagai **exploratory, post-freeze**:
- Spesifikasinya dicatat di decision log D-40 sebelum dijalankan.
- Analisis ini tidak memakai TEST.
- Analisis ini tidak mengubah angka utama.

Sebagai pemeriksaan kewajaran, F1 di target VAL mendekati F1 di target TEST pada contoh berikut; kemiripan ini bukan bukti replikasi independen (0,928 vs 0,922; 0,783 vs 0,790).

### C2. DA-GAFS (arahan pembimbing, RQ6)

**Q: Apa kepanjangan DA-GAFS? Apakah ini genetic algorithm?**
A: Direction-Aware, Generalization-Aware Feature Selection. Bukan genetic algorithm: ini ranking terpadu (C3) ditambah
aturan multi-objective (C4) berupa kurva AP lintas sumber vs biaya parsing+ekstraksi, dengan aturan pemilihan tetap
(termurah dalam toleransi 0,01 AP dari AP terbaik setiap ranking, dengan toleransi yang sama seperti budget v1). Tafsiran ini dicatat di D-41.

**Q: DA-GAFS memakai label dataset target. Bukankah itu kebocoran?**
A: Label FIT koleksi target dipakai **hanya untuk memilih fitur dan kombinasi model**, tidak untuk melatih model atau
memilih threshold. Evaluasi memakai target **VAL**, yang domain-nya terpisah dari FIT dan tidak pernah dilihat. Jadi ini
setting multi-source, bukan zero-shot, dan kami menyatakannya eksplisit di paper. Uji yang benar-benar zero-shot butuh
evaluasi yang tidak diwakili dua koleksi ini; proyek saat ini tidak mengklaim generalisasi tersebut dan tidak membutuhkan dataset tambahan untuk tugas.

**Q: Kenapa tidak dievaluasi di TEST?**
A: TEST sudah dibuka sekali untuk protokol v1 yang dibekukan. Memakai TEST lagi untuk metode yang dirancang setelah
melihat hasil v1 berarti reuse holdout. Aturan proyek: perubahan memerlukan protocol v2 dan holdout baru, atau dilabel
exploratory. Hasil VAL target mendekati TEST pada dua contoh yang dilaporkan; itu pemeriksaan deskriptif, bukan validasi independen baru (LightGBM 0,928 vs 0,922 dan 0,783 vs 0,790).

**Q: Apakah gate arah membantu atau gagal?**
A: Efeknya berbeda menurut classifier. Kontras matched-k HP→EBBU adalah −0,007 untuk RF dan +0,006 untuk LightGBM. Gate menurunkan skor/ranking; fitur konflik tidak dilarang masuk. F23 masuk kembali pada prefix final 35 fitur. Prefix berubah dalam banyak fitur, sehingga hasilnya tidak membuktikan efek tunggal F23 atau interaksi fitur.

**Q: Kalau DA-GAFS dekat ALL, apa kontribusinya?**
A: Protokol dan ablation memperlihatkan batas seleksi: C1 tidak teridentifikasi pada budget 35 karena XS-I/XS-IS identik; gate memberi hasil campuran; aturan biaya memilih budget berbeda menurut ranking; dan FIT memilih LightGBM tunggal. XS-I 12 fitur adalah temuan post-hoc, bukan kemenangan seluruh komponen DA-GAFS.

**Q: Evaluasi subset 12 fitur itu post-hoc. Bagaimana mempertanggungjawabkannya?**
A: Diputuskan setelah melihat kurva **FIT** (bukan target VAL). Titiknya dipilih oleh aturan yang sama yang sudah
ditetapkan, tidak ada parameter yang diubah, dan statusnya dilabel post-hoc di D-42, paper, notebook dan slide.
Alasannya: pada k*=35 XS-I dan XS-IS memilih set yang sama dan konfigurasi ini dekat ALL, sehingga komponen biaya tidak bisa dinilai tanpa evaluasi ini.

**Q: Subset lintas sumber memakai 12 fitur, STABLE-PI dari HP hanya 8. Bukankah menangnya karena fiturnya lebih banyak?**
A: Sebagian mungkin, dan ini kami tulis di paper: perbandingannya tidak pada k yang sama. Dua hal membatasi penjelasan itu.
(1) Untuk RF, subset 12 fitur juga mengalahkan ALL dengan 37 fitur di HP→EBBU (+0,013), jadi "lebih banyak fitur" saja
tidak cukup menjelaskan. (2) Untuk LightGBM, ALL masih lebih baik (−0,022), jadi kami tidak mengklaim subset ini
mengungguli semua fitur. Uji matched-k antara ranking lintas sumber dan source-only adalah langkah berikutnya.

**Q: Error analysis HP→EBBU: kenapa banyak URL benign EBBU tanpa subdomain ditandai phishing?**
A: Pembalikan subdomain tidak menjelaskan false positive ini, karena di HP URL tanpa subdomain justru cenderung benign.
Pembalikan itu menjelaskan sisi lain, yaitu phishing EBBU dengan satu subdomain yang lolos (FNR 53%). Contoh FP paling
yakin adalah URL benign plain-HTTP yang panjang dengan path dokumen/tracking. Kami tidak mengklaim penyebab tunggal.

**Q: Kenapa C1 (XS-IS − XS-I) bernilai tepat 0?**
A: Pada k=35 kedua ranking memilih himpunan fitur yang sama (ALL dikurangi dua fitur yang hampir konstan). Efek C1 tidak
bisa dipisahkan pada budget itu. Pada k* masing-masing (12 vs 13), XS-IS sedikit di bawah XS-I di keempat sel
(selisih ≤ 0,009 F1), jadi menambahkan stabilitas di atas importance gabungan tidak membantu di benchmark ini.

**Q: Kenapa ensemble tidak lebih baik?**
A: Ensemble penuh memiliki F1 lebih rendah pada target VAL arah sulit. LogReg juga mentransfer buruk pada RQ5, tetapi perbandingan ini tidak mengisolasi kontribusi setiap anggota. Aturan C5 memilih kombinasi dengan AP lintas
sumber di FIT, yaitu LightGBM tunggal, dan itu terkonfirmasi di VAL. Ensemble berbobot atau stacking adalah langkah
berikutnya, bukan klaim saat ini.

### D. Kejujuran tentang masalah historis (siapkan, jangan disembunyikan)

**Q: Di repo ada catatan pelanggaran loader dan SHAP yang gagal. Apa itu?**
Audit internal menemukan dua hal: analisis SHAP lama membaca label TEST di luar evaluator, dan sebagian residual
additivity SHAP RF melebihi toleransi (penyebabnya threshold float32 di library SHAP).
Penanganannya:
- Jalur lama diblok.
- Koreksi SHAP dilakukan sebagai exploratory, tanpa label TEST, dan seluruh 24 kohort lulus toleransi 1e-6.
- Jejaknya tetap disimpan.

Angka klasifikasi utama tidak terpengaruh, karena berasal dari evaluator.

**Q: Freeze ditandatangani oleh AI agent?**
Ya, atas instruksi eksplisit penulis, dan ini tercatat apa adanya (D-14). Freeze adalah kontrol prosedural; tanggung
jawab ilmiah tetap pada penulis.

### E. Biaya dan dampak praktis

**Q: Penghematan latensinya berapa? Layak?**
Untuk satu URL dengan satu thread, subset butuh 0,75–1,10× waktu ALL; untuk batch 1024 dengan 4 thread 0,47–1,01×.
Parsing dan ekstraksi adalah bagian besar dari biaya, dan inferensi pohon hampir tidak bergantung pada k.
Kesimpulannya, penghematan kecil dibanding kehilangan akurasi transfer.

**Q: Apa implikasi praktisnya?**
1. Jangan percaya akurasi dalam satu dataset untuk deployment.
2. Jangan memangkas fitur hanya berdasarkan satu sumber.
3. Waspadai cue yang bergantung era, seperti HTTPS. Phishing modern banyak memakai HTTPS, sehingga cue ini bisa
   melemah. Ini hipotesis untuk future work, bukan klaim.

### F. Refleksi (diminta eksplisit oleh tugas)

**Q: Apakah Anda mendapatkan yang diinginkan?**
Sebagian. Hipotesis stabilitas didukung di satu arah. Harapan bahwa model ringkas tetap tahan lintas dataset tidak
didukung. Yang didapat adalah mekanisme kegagalan yang jelas.

**Q: Apa yang akan dilakukan berbeda?**
- Baseline LogReg dan aturan HTTPS dipra-registrasi.
- EDA kelas-kondisional kedua sumber dilakukan *sebelum* merancang selektor.
- Rencanakan repeated domain-group FIT/VAL splits di EBBU/HP; TEST beku tidak dipakai memilih metode.
- Kontras berbasis AP dilaporkan berdampingan dengan F1.

**Q: Future work?**
1. Uji sensitivitas split dan perbandingan selektor pada budget sama dalam FIT/VAL EBBU/HP.
2. Data terbaru dengan split temporal.
3. Rekalibrasi threshold tanpa label dibandingkan dengan UDA.

Semuanya memerlukan protokol v2 dan holdout baru.

---

## 4. Kelemahan yang sebaiknya diakui sendiri sebelum ditanya
- Hanya dua dataset publik lama; satu split; tiga seed.
- STABLE-PI tidak menyamai ALL; manfaatnya hanya di satu arah.
- RQ5 dan RQ6 bersifat exploratory dan dilakukan setelah freeze (walau tanpa TEST); evaluasi subset 12 fitur adalah post-hoc (D-42).
- DA-GAFS memakai label FIT koleksi target untuk seleksi; ini bukan transfer zero-shot dan tidak ada sumber ketiga.
- Efek gate arah berbeda menurut classifier; lihat klarifikasi terbaru di bawah.
- Data mentah tidak bisa diredistribusi (lisensi tidak jelas); repo menyediakan downloader dan hash.

## 5. Klaim yang tidak boleh diucapkan
- "Metode kami lebih baik dari UDA / dari paper X." Tidak pernah dibandingkan pada kondisi identik.
- "Robust terhadap zero-day atau phishing modern." Datanya lama.
- "SHAP membuktikan fitur X menyebabkan prediksi." Hanya deskriptif.
- "Signifikan secara statistik" untuk seluruh keluarga uji. Tidak ada koreksi familywise.
- "DA-GAFS mengalahkan ALL" atau "DA-GAFS bekerja tanpa data target." Keduanya tidak benar.
- "Fitur yang berbalik arah harus dibuang." Hasil kami justru menunjukkan sebaliknya untuk model pohon.

## 6. Checklist sebelum presentasi
- [ ] Isi nama lengkap dan email kedua anggota di `manuscript/corrected/main.tex` dan `slides/slides.tex`, lalu kompilasi ulang.
- [ ] Anggota kedua melakukan commit sendiri ke repo (penilaian berdasarkan kontribusi commit).
- [ ] Latihan 15 menit dengan `slides/slides.pdf` (22 slide termasuk 2 backup; bagian DA-GAFS slide 13–17).
- [ ] Buka notebook Part 10 (diagnostik RQ5), Part 11 (DA-GAFS/RQ6), atau Part 12 (ringkasan) sebagai demo bila diminta.


## Klarifikasi hasil untuk defense — 29 November 2026

- Asal koleksi berbeda dari asal file: EBBU berasal dari penelitian Sahingoz/Buber (PhishTank dan hasil Yandex menurut Rashid §4.2); HP dikompilasi Rashid dari HISPAR dan Phishstats (19 Juni–26 Agustus 2022 untuk phishing, skor >5). Repo/commit mengidentifikasi file yang dipakai. Tanggal koleksi EBBU dan benign HP tidak dipastikan oleh audit ini.
- C1 adalah stabilitas lintas sumber; XS-I hanya memakai pooled importance. XS-I yang berhasil tidak membuktikan manfaat C1. Pada k=35, XS-I dan XS-IS identik.
- Gate mengubah ranking, bukan menghapus permanen. F23 masuk kembali pada subset DA-GAFS 35 fitur. Kontras gate HP→EBBU: RF −0.007 [−0.011, −0.004], LightGBM +0.006 [+0.002, +0.010]. Jangan menyebut gate selalu merugikan. Angka kutipan ini mengikuti macro hasil, bukan sumber angka naskah.
- XS-I 12 fitur adalah post-hoc. Terhadap STABLE-PI, budget dan akses label berubah; terhadap ALL, hasil HP→EBBU lebih baik untuk RF dan lebih buruk untuk LightGBM. Rasio biaya 0.53 hanya parsing+ekstraksi.
- Perbedaan HTTPS, periode dan proses pengumpulan bukan bukti mekanisme kausal. Kinerja LogReg sendiri tidak mengisolasi kontribusinya pada selisih ensemble.


## Dua contoh interpretasi untuk presentasi

- URL-weighted F1 LightGBM ALL EBBU→HP naik 0,902→0,922, sedangkan domain-balanced F1 turun 0,872→0,796 (semua dari macro hasil tersimpan). Pembobotan domain memberi bobot total sama pada tiap domain; ini bukan rata-rata F1 per domain. Jadi kesimpulan transfer bergantung pada unit pembobotan.
- RF ALL EBBU→HP memiliki recall 0,017 pada threshold yang dibatasi FPR source VAL ≤1%. F1 0,917 memakai threshold F1-max yang berbeda. Jangan memakai skor F1-max untuk menjanjikan recall pada operating point lain.


## Tambahan D-47 (2 Desember 2026): pertanyaan yang mungkin muncul

- **"Kenapa pooled jauh lebih baik dari DA-GAFS, dan apa artinya?"** Pooled melatih satu model 37 fitur pada FIT EBBU+HP: F1 VAL LightGBM 0,900 (EBBU) dan 0,951 (HP). DA-GAFS memakai label yang sama hanya untuk memilih fitur dan model, dan tetap setara ALL source-only (0,789 dan 0,928). Jadi label target lebih berguna sebagai data latih daripada sebagai sinyal seleksi. Ini hasil eksploratif, satu split VAL, bukan transfer. Jangan klaim DA-GAFS berguna untuk kinerja; paling jauh ia alat diagnosis arah yang berbalik.
- **"Apakah kenaikan F1 EBBU→HP berarti transfer lebih baik?"** Tidak sepenuhnya. HP punya porsi phishing lebih tinggi (0,604 vs 0,526). F1 ternormalisasi 0,684 (HP) vs 0,683 (internal), jadi kenaikan F1 sebagian besar efek prevalensi. MCC (0,819 vs 0,789) dan FPR (5,4% vs 12,6%) masih sedikit lebih baik; jangan bilang selisihnya hilang total.
- **"STABLE-PI hanya tukar satu fitur dan hampir sama dengan semua-phishing?"** Benar dan sudah ditulis (D-46). Semua-phishing F1 0,689 pada EBBU. Jangan menyebut F1 itu "sama dengan tebakan semua phishing": MCC model masih jauh di atas 0.
- **Batas klaim:** ada pilot lain (netralisasi skema penuh, cap URL per domain, split berulang, EM prior shift) yang dihitung di TEST v1 dan tidak boleh dikutip sebagai hasil konfirmatori. Hanya F1_norm/MCC/FPR dari ringkasan tersimpan dan pooled di VAL (D-47) yang ada di paper.
