# Revisi kejelasan klaim, dataset dan metode — 29 November 2026

Revisi editorial D-43 mengikuti instruksi pengguna untuk memperjelas klaim, asal dataset dan metode. Ini bukan eksperimen baru atau perubahan protokol. Tidak ada angka hasil generator yang diedit, model yang dilatih ulang, label individual TEST yang dibaca, atau URL dataset yang dibuka.

## Perubahan

- Methods membedakan asal koleksi dari asal file. EBBU dijelaskan melalui account Rashid §4.2: PhishTank untuk phishing dan hasil query Yandex untuk benign; HP dikompilasi Rashid dari HISPAR dan Phishstats, dengan rentang tanggal phishing serta filter skor yang dilaporkan. Metadata file/commit, asumsi label, bukti mapping berbasis jumlah kelas dan batas tanggal koleksi dijelaskan terpisah. R15 tidak diklaim sebagai pembuat EBBU atau sumber dataset yang dipakai proyek.
- Methods merinci normalisasi/clipping PI, bobot dua sumber, point-estimate gate, fungsi bootstrap tanda sebagai diagnostik, tie-break ranking, aturan per-ranking AP tolerance, seed pemilihan, jumlah pengulangan timing, batch dan thread C5. Gate hanya menurunkan ranking; konflik tetap memenuhi syarat masuk dalam prefix panjang.
- Abstract, Introduction, Results, Discussion dan Conclusion membedakan C1 stability dari XS-I pooled importance. XS-I/XS-IS identik pada budget 35; manfaat C1 belum teridentifikasi di titik itu. Efek gate RF/LightGBM dijelaskan berbeda; F23 tetap masuk subset akhir. Perbandingan prefix tidak diklaim membuktikan efek kausal F23.
- Hasil XS-I 12 fitur dilabel post-hoc. Perbandingan dengan STABLE-PI mengubah budget dan akses label; perbandingan dengan ALL tetap melaporkan RF positif dan LightGBM negatif. Rasio biaya berlaku untuk parsing+ekstraksi, bukan latensi deteksi end-to-end.
- Klaim kesetaraan, efek periode, dan kontribusi kausal LogReg pada ensemble dibatasi. C5 membandingkan seluruh kandidat pada FIT, tetapi pelaporan VAL hanya membandingkan pilihan terpilih dan ensemble penuh.
- Slide, notebook dan catatan defense diselaraskan. Introduction diringkas agar penambahan rincian metode tidak memperpanjang isi di luar batas laporan. Notebook hanya diubah pada markdown; seluruh sel dijalankan kembali.

## Bukti pemeriksaan

- PDF laporan berhasil dikompilasi ulang dengan `pdflatex` dua pass akhir; 10 halaman termasuk referensi. Slides 22 halaman. Log akhir tanpa `Overfull`, undefined references atau peringatan perubahan label. Semua halaman dirender; overview dan detail revisi diperiksa secara visual. Tabel kontras yang padat tetap merupakan peluang perbaikan keterbacaan dari audit sebelumnya.
- `artifacts/clarity_revision_20261129/checks.json` menyimpan hash PDF, hash berkas numerik LaTeX dan bukti integritas 133 entri freeze serta 55 keluaran terlindungi. Seluruh macro hasil aktif terdefinisi. `git diff` untuk sumber numerik `.tex` di `manuscript/corrected/generated`, `src/` dan `configs/` kosong; perubahan figur lama yang sudah ada sebelum pekerjaan ini dipertahankan.
- Notebook: 66/66 sel kode lulus, nol error, freeze/keluaran penelitian tidak berubah. Hash notebook sekarang cocok dengan `artifacts/notebook_audit/execution.json`; riwayat eksekusi tersimpan pada berkas bertimestamp.
- Full `python -m pytest -q`: **87 passed in 399.73s (0:06:39)**, exit code 0. Ringkasan output tersimpan pada `artifacts/clarity_revision_20261129/pytest_result.txt`. Gate submission historis yang gagal provenance macro tidak diubah pada revisi editorial ini.

Nama anggota pertama, afiliasi/email, bukti kontribusi commit anggota kedua dan kesiapan akses penilai tetap perlu diselesaikan. Revisi ini memperbaiki kejelasan ilmiah; tidak menyatakan paket sudah siap dikumpulkan.
