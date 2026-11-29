# Penyempurnaan final dalam lingkup dua dataset — 29 November 2026

Instruksi pengguna terbaru: ketentuan lama sepuluh paper telah diganti menjadi
**dua paper utama dan dua dataset**. D-44 mencatat keputusan ini. Paper utama
tetap Sánchez-Paniagua 2022/Rashid 2024; dataset tetap EBBU-2017/HP. Referensi
pendukung tetap ada. Tidak ada perluasan daftar pustaka, dataset, model, fitur,
split atau eksperimen pada revisi ini.

## Perubahan yang diterapkan

1. ALL diberi label baseline langsung untuk menilai seleksi fitur; MEAN-PI pada
   matched-k menjadi pembanding ranking. Baseline LogReg/HTTPS tetap dilabel
   exploratory FIT/VAL dan tidak dicampur dengan TEST beku.
2. Discussion menampilkan dua estimand dari hasil tersimpan: LightGBM ALL yang
   dilatih EBBU naik 0.902→0.922 pada F1 URL-weighted, tetapi turun 0.872→0.796
   pada F1 domain-balanced. Definisi domain-balanced dijelaskan sebagai bobot
   URL 1/ukuran domain, bukan rata-rata F1 tiap domain. Interpretasi tidak
   menyimpulkan efek kausal murni source shift.
3. RQ1 menambahkan contoh risiko operating point: RF ALL EBBU→HP mempunyai
   recall 0.017 pada threshold source-VAL FPR ≤1%, sedangkan F1 0.917 berasal
   dari threshold F1-max yang berbeda. Kedua angka diverifikasi terhadap
   agregat tersimpan dan tetap dimasukkan ke naskah melalui macro generator.
4. Tabel error analysis dan baseline yang sudah tersedia dipertahankan;
   catatan review yang menganggap tabel/slide/LaTeX belum tersedia berasal
   dari versi lama dan tidak dipakai sebagai alasan menduplikasi eksperimen.
5. Future Work dan refleksi kini berfokus pada repeated FIT/VAL group splits,
   diagnostik gate, threshold transfer, serta biaya/pembobotan dalam EBBU/HP.
   Tidak ada rencana pengadaan dataset ketiga dalam pekerjaan tugas ini.
   Batas klaim di luar kedua koleksi tetap diungkapkan.
6. Slide, notebook, README, PRD, positioning dan defense mengikuti lingkup yang
   sama. `docs/submission_checklist.md` menunjuk berkas final dan menjelaskan
   kelengkapan administratif yang masih memerlukan data/tindakan tim.

## Verifikasi

- Seluruh 133 entri freeze dan 55 keluaran terlindungi valid.
- Semua 30 berkas `manuscript/corrected/generated/` identik dengan snapshot
  sebelum revisi, termasuk macro, tabel, provenance dan figur.
- Dua primary reference ID tetap R15/R2. Bibliografi aktif tetap lima entri:
  dua paper utama serta tiga referensi pendukung, sesuai penjelasan lingkup.
- Notebook dijalankan ulang: 66/66 sel lulus, nol error, hash bukti eksekusi
  cocok dengan notebook terbaru. Keluaran penelitian tidak berubah.
- PDF laporan 11 halaman: **10 halaman isi dan halaman 11 hanya referensi**,
  sesuai pengecualian halaman referensi pada instruksi tugas. Slide 22 halaman.
  Kompilasi akhir tanpa Overfull, undefined references atau perubahan label.
  Semua halaman dirender; slide RQ1 dan halaman kesimpulan diperiksa visual.
- Bukti disimpan di `artifacts/two_dataset_final_20261129/`, terutama
  `checks.json` dan `generated_before.json`. Skrip pemeriksaan tidak membaca
  label individual TEST atau membuka URL dataset.
- Full `python -m pytest -q`: **87 passed in 340.17s (0:05:40)**,
  exit code 0. Ringkasan hasil pada `artifacts/two_dataset_final_20261129/pytest_result.txt`.

Revisi selesai secara editorial setelah verifikasi, tetapi tidak mengisi nama
anggota pertama/afiliasi/email fiktif, tidak membuat kontribusi Git anggota
lain, dan tidak mengklaim LMS sudah dikirim atau presentasi sudah dilaksanakan.
Gate publikasi historis yang gagal provenance macro masih menjadi pekerjaan
terpisah; tidak diubah agar kelulusannya semu.
