# Perapian notebook untuk pembaca — 29 November 2026

Revisi D-45 memperbaiki penyajian notebook tanpa mengubah metode atau hasil
penelitian. Lingkup tetap dua paper utama dan EBBU/HP.

Perubahan utama:

- Pembukaan dipadatkan menjadi tujuan, dua tahap akses data dan panduan alur.
  Status tugas dan kronologi audit tidak lagi mendominasi halaman awal.
- Hasil utama, SHAP, RQ5 dan DA-GAFS dipisahkan menjadi Part 8–11. Part 12
  memiliki enam penjelasan dan enam cell ringkasan, masing-masing untuk satu RQ.
- Semua step memiliki penjelasan sebelum kode; penomoran lokal berurutan.
  Kalimat menerangkan tujuan dan interpretasi, menggantikan 18 callout
  “What to check” yang berulang. Tidak ditambahkan emoji atau gaya promosi.
- Status review R2/HP diperbarui. Bukti encoding dibaca dari agregat tersimpan,
  bukan label individual. Kesamaan VAL/TEST tidak disebut replikasi independen.
- Konflik query, k=35, cakupan timing dan peran ranking gate dijelaskan tepat.
  Ringkasan keluaran kode kini menyatakan F23 tetap masuk subset akhir.
- Riwayat kegagalan SHAP/loader dipertahankan pada catatan yang dapat dilipat
  dan dokumen audit. Current correction tetap eksploratif; bukti lama tidak
  dihapus dan toleransi additivity tidak diubah.
- `notebooks/build_notebook.py` adalah generator historis; guard baru menolak
  penimpaan notebook aktif agar narasi lama tidak kembali saat dijalankan.

Verifikasi akhir:

- 162 cell total, terdiri dari 71 kode dan 91 markdown. Penambahan lima kode
  berasal dari pemisahan cell ringkasan panjang menjadi enam ringkasan.
- 71/71 cell dieksekusi, nol output error, dan hash bukti eksekusi cocok dengan
  notebook terbaru. 61 cell kode identik dengan versi sebelum revisi; cell
  yang berubah hanya menyajikan agregat, guard dan ringkasan.
- Markdown 3.528→3.154 kata. Setiap heading step memiliki pemisah paragraf,
  deskripsi dan cell kode yang mengikutinya.
- 85 berkas analisis/evaluasi/generated identik dengan snapshot sebelum edit;
  133 entri freeze terverifikasi. Tidak ada fitting/evaluasi penelitian baru,
  pembacaan label individual TEST atau pembukaan URL dataset.
- Preview HTML lokal diekspor dengan gambar tertanam. Pembukaan, transisi
  SHAP→RQ5, DA-GAFS dan ringkasan diperiksa melalui screenshot. Catatan audit
  dan riwayat SHAP tertutup secara default; body audit benar-benar tersembunyi.
- Full `python -m pytest -q`: **87 passed in 375.66s (0:06:15)**, exit code 0.
  Tes berjalan setelah edit kode; koreksi terakhir hanya HTML markdown untuk
  tampilan details, kemudian notebook dijalankan dan diverifikasi ulang.

Bukti dan salinan notebook sebelum edit dipertahankan pada direktori run
yang ditunjuk `artifacts/notebook_editorial_20261129/latest.json`. `checks.json`
memuat hash dan pemeriksaan struktur; `visual_checks.json` memuat pemeriksaan
tampilan; `notebook_review.html` adalah preview, bukan pengganti `.ipynb` final.
