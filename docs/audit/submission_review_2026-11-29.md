# Cross-check kesiapan pengumpulan tugas — 29 November 2026

**Putusan: belum siap dikumpulkan dalam keadaan sekarang.** Materi riset dan berkas utama tersedia; pekerjaan tersisa terutama kelengkapan tim, pembatasan klaim, keterbacaan hasil, dan konsistensi bukti versi final. Hasil negatif tidak membuat tugas gagal dan tidak perlu diganti dengan eksperimen yang mencari skor lebih tinggi.

Audit mengikuti `docs/PRD.md`, seluruh keputusan sampai D-42, revisi `PRD (1).md`, serta pemetaan deliverable pada `docs/project_positioning.md` dan `docs/defense_qa.md`. Kepatuhan administratif dinilai terhadap persyaratan yang terdokumentasi di repositori; formulir/rubrik LMS yang tidak tersedia tidak dianggap sudah diperiksa. Tidak ada URL dalam dataset yang dibuka atau label individual TEST yang dideserialisasi oleh audit ini. Berkas label/prediksi hanya di-hash untuk pemeriksaan integritas. Pengujian integrasi memakai data sintetis.

**Perubahan bersamaan terdeteksi:** naskah, slide, PDF dan catatan defense berubah oleh proses lain selama audit. Pemeriksaan awal melihat PDF 10 halaman; pemeriksaan ulang melihat 11 halaman dengan referensi mulai halaman 10. Snapshot PDF yang diperiksa disimpan di `artifacts/submission_review_20261129/*_reviewed_snapshot.pdf`, dengan hash pada `checks.json`; hasil awal dipertahankan pada `checks_initial.json`. Perubahan setelah snapshot memerlukan pemeriksaan ulang. Audit ini tidak mengedit naskah, slide, notebook, atau angka eksperimen.

## Hasil yang sudah terverifikasi

| Bagian | Temuan pada versi lokal |
|---|---|
| Integritas eksperimen | Seluruh 133 entri freeze valid; 55 keluaran terlindungi tidak berubah. |
| Audit numerik baru | `notebooks/audit_publication.py` selesai; bukti pada `artifacts/publication_audit/cycle_20261129T062543405541Z.json`. Verifikasi skor/ambang/rekonsiliasi agregat dibedakan dari penghitungan ulang AP/AUC dan bootstrap berbasis label TEST. |
| Laporan aktif | Pada snapshot ulang: `manuscript/corrected/main.pdf` berjumlah 11 halaman, referensi mulai halaman 10. Isi masih berada dalam maksimum 10 halaman isi bila referensi boleh ekstra; gate lama membatasi total PDF ≤10 sehingga perlu diselaraskan dengan aturan tugas. Tidak ditemukan `??`, macro hasil yang tidak terdefinisi, atau `Overfull` dalam log. Semua halaman dirender untuk inspeksi. |
| Slides | `slides/slides.pdf`: 22 halaman termasuk dua backup. Tidak ditemukan `??` atau `Overfull` dalam log. Semua slide dirender untuk inspeksi. Durasi presentasi belum diuji dengan latihan nyata. |
| Notebook tersimpan | Valid secara struktur; 66/66 sel kode memiliki execution count, nol output error. Ini pemeriksaan hasil tersimpan, bukan eksekusi ulang notebook pada audit ini. |
| Cakupan tugas | Dua classifier, baseline LogReg/aturan HTTPS, EDA, error analysis, pembahasan, refleksi, future work, dan ekstensi lima komponen tersedia. |
| Paper utama | R15 Sánchez-Paniagua (2022) dan R2 Rashid (2024) tercatat sebagai dua paper utama dengan review full text. Berdasarkan tanggal publikasi tersimpan, keduanya tetap masuk jendela maksimum lima tahun pada tanggal audit; R15 berada di luar prioritas tiga tahun. Metadata/quartile tidak diverifikasi ulang secara daring. |

## Yang perlu dibereskan sebelum dikumpulkan

1. **Lengkapi identitas tim.** `manuscript/corrected/main.tex:27` masih berisi `[TEAM MEMBER 1 FULL NAME]`, afiliasi dan email placeholder. `slides/slides.tex:24` juga masih memuat placeholder anggota pertama. Mosa Ebrahemi sudah tercantum. Isi data yang benar, kemudian kompilasi ulang kedua PDF.

2. **Selaraskan klaim DA-GAFS dengan ablation.** Abstract, Discussion, Conclusion dan slide 15/17/18 masih merangkum gate sebagai tidak membantu/merugikan dan menyiratkan fitur dibuang permanen. Artefak macro justru memasukkan F23 dalam 35 fitur final. Kontras gate matched-k pada HP → EBBU berbeda menurut classifier: RF negatif, LightGBM positif. Pada matched-k=35, XS-I dan XS-IS memilih set sama sehingga manfaat C1 belum terisolasi. Nyatakan hasil campuran, peran gate sebagai pengubah ranking, dan batas identifikasi efek setiap komponen. Hindari klaim sinyal kondisional atau mekanisme periode yang belum diuji langsung.

3. **Pisahkan hasil framework lengkap dari hasil ablation XS-I.** Ringkasan harus menyebut bahwa subset 12 fitur adalah XS-I dalam evaluasi post-hoc, sedangkan DA-GAFS lengkap memilih 35/37 fitur. Keunggulan terhadap STABLE-PI juga mengubah budget dan akses label; itu tidak mengisolasi efek memakai dua sumber. Terhadap ALL pada target VAL HP → EBBU, XS-I menghasilkan ΔF1 +0.013 untuk RF dan −0.022 untuk LightGBM (tabel hasil generator), sehingga klaim kemenangan umum tidak didukung. Rasio waktu 0.53 hanya parsing+ekstraksi pada run RQ6, bukan percepatan end-to-end universal.

4. **Perbaiki inkonsistensi slide tentang akses target.** Slide 4 (`slides/slides.tex:73`) menyatakan “No target data at all”. v1 tetap memakai identitas target untuk purge dan pool VAL untuk timing; DA-GAFS memakai label FIT kedua koleksi untuk seleksi. Gunakan batas yang tepat: source-only berlaku pada fitting/seleksi/kalibrasi v1; RQ6 adalah multi-source exploratory pada target VAL. Slide 13 sudah menerangkan RQ6 lebih tepat.

5. **Perbarui bukti notebook dan gerbang submit.** `python notebooks/check_submission.py` benar-benar dijalankan dan keluar kode 1 pada assertion provenance di `check_corrections.py:69`, dengan daftar `['topGroupA', 'topGroupB', 'shapAddErr']`. Koreksi top-group sudah tercatat pada D-40; kegagalan ini bukan bukti semua angka eksperimen salah. Hash notebook aktif juga tidak cocok dengan `artifacts/notebook_audit/execution.json`. Setelah revisi final, jalankan kembali notebook dan simpan bukti sesuai hash akhir. Gerbang lama perlu memeriksa ketiga berkas macro aktif dan placeholder sekarang, tanpa menghapus validasi atau mengabaikan perubahan secara umum.

6. **Pastikan kontribusi dan akses repository untuk dosen.** `git shortlog -sne HEAD` hanya memperlihatkan satu author lokal (7 commit); bukti commit anggota kedua belum ada di histori lokal yang diperiksa. Checklist tugas memang meminta kontribusi commit. Banyak revisi final masih modified/untracked. Anggota kedua perlu membuat kontribusi dan commit miliknya sendiri; kemudian versi final perlu dicatat/disinkronkan. Status akses remote tidak diuji pada audit ini. README kini menyebut publik, sementara D-39 merekam pembuatan awal privat; jangan memakai catatan historis itu untuk menyimpulkan visibilitas sekarang. Pastikan tautan bisa dibuka penilai. Clone biasa mengecualikan model, data per-record, dan array SHAP sehingga notebook penuh tidak otomatis berjalan dari clone saja. Jelaskan kebutuhan artefak lokal dan sediakan materi penilaian yang diizinkan.

7. **Rapikan keterbacaan dan petunjuk final.** Tabel XIII pada halaman 9 sangat kecil; beberapa label gambar juga padat. Perbesar/pecah tabel dan hindari mengecilkan seluruh tabel dengan `resizebox`. Tanda “would have lost −0.031” perlu dinyatakan sebagai penurunan sebesar 0.031 atau delta bertanda dengan definisi jelas. README masih menampilkan build utama ke naskah historis, sementara versi aktif di `manuscript/corrected`; dokumen positioning/readiness juga memuat jumlah halaman dan status lama. Arahkan dosen ke satu versi final. Latih slide utama selama 15 menit; 22 slide saja belum membuktikan durasinya sesuai.

## Berkas yang menjadi kandidat pengumpulan

- Laporan: `manuscript/corrected/main.pdf` dan sumber LaTeX beserta `generated/` serta `refs.bib` bila diminta.
- Presentasi: `slides/slides.pdf` dan sumbernya bila diminta.
- Notebook: `notebooks/phishing_research_pipeline.ipynb`, setelah eksekusi akhir dan bukti hash diperbarui.
- Kode: `src/`, `configs/`, dependency files, README, provenance dan hasil agregat yang diizinkan; jangan mengirim seluruh direktori `artifacts/` tanpa seleksi.
- Tautan repository dengan akses penilai dan kontribusi anggota yang dapat diperiksa.

Venue jurnal, DOI rilis dan lisensi kode belum selesai menurut dokumentasi lama. Itu dicatat sebagai urusan publikasi, bukan otomatis penghalang tugas kuliah kecuali rubrik pengumpulan mewajibkannya. Hak redistribusi dataset tetap perlu dihormati. Tidak diperlukan TEST baru untuk memperbaiki identitas, framing klaim, layout, dan bukti eksekusi.

## Pengujian dan batas audit

Pengujian penuh `python -m pytest -q` selesai dengan **87 passed in 392.55s (0:06:32)**, exit code 0. Gerbang submission diuji terpisah dan gagal seperti dijelaskan di atas; kelulusan pytest tidak berarti paket sudah siap dikumpulkan. Bukti pemeriksaan baru: `artifacts/submission_review_20261129/checks.json`, render halaman/slide di direktori yang sama, dan skrip `docs/audit/check_readiness_2026_11_29.py`.

Audit ini tidak melatih ulang seluruh penelitian, tidak menjalankan ulang notebook, tidak menghitung ulang AP/AUC atau bootstrap TEST dari label individual, tidak memeriksa akses akun dosen, dan tidak menjalankan latihan presentasi. Hasil teknis yang lolos tidak menutup pekerjaan administratif maupun pembatasan klaim di atas.
