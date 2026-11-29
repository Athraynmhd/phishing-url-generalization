# Paket pengumpulan final

**Ketentuan terbaru dari pengguna (D-44): dua paper utama dan dua dataset.**
Tidak perlu sepuluh paper atau penambahan dataset. Referensi pendukung dalam
daftar pustaka tidak mengubah jumlah paper utama.

| Komponen | Isi |
|---|---|
| Paper utama 1 | Sánchez-Paniagua dkk. (2022), *Phishing URL Detection: A Real-Case Scenario Through Login URLs*, DOI 10.1109/ACCESS.2022.3168681 |
| Paper utama 2 | Rashid dkk. (2024), *Phishing URL detection generalisation using Unsupervised Domain Adaptation*, DOI 10.1016/j.comnet.2024.110398 |
| Dataset A | EBBU-2017, repositori `https://github.com/ebubekirbbr/pdd`, commit dipin pada manifest |
| Dataset B | HISPAR–Phishstats/HP, repositori `https://github.com/fariza25/PhishingURLDetection`, hanya keluarga `hp_*` sebagai B |

R15 menjadi landasan classifier/representativitas; R2 menjadi landasan transfer
dan asal HP. Paper utama tidak harus masing-masing menciptakan dataset yang
dipakai. Penelitian memakai ulang dua koleksi historis; tidak mengklaim
replikasi persis metode terbaik kedua paper atau generalisasi universal.

## Berkas yang diarahkan untuk penilaian

Path relatif terhadap root repositori:

- `manuscript/corrected/main.pdf`: laporan final aktif (10 halaman isi + 1 halaman khusus referensi), bukan `manuscript/main.pdf` historis.
- Seluruh `manuscript/corrected/`: sumber LaTeX, `sections/`, `generated/`, `refs.bib`, dan `IEEEtran.cls` untuk kompilasi.
- `notebooks/phishing_research_pipeline.ipynb`: notebook utama dengan keluaran tersimpan dan bukti eksekusi terbaru.
- `slides/slides.pdf` dan `slides/slides.tex`: presentasi; sumber slide memerlukan struktur `manuscript/corrected/generated/` tetap utuh.
- `src/phishresearch/`, `configs/`, `pyproject.toml`, `requirements-research.txt`, `requirements.lock`: kode dan dependensi.
- `README.md`: petunjuk menjalankan dan batas distribusi artefak.
- Tautan repositori: `https://github.com/Athraynmhd/phishing-url-generalization`.

Data mentah, model, dan array SHAP tidak otomatis ikut clone. Jelaskan kebutuhan
artefak lokal untuk menjalankan ulang notebook penuh; keluaran notebook tersimpan
dapat diperiksa. Jangan mengirim seluruh artefak per-record atau salinan paper
pihak ketiga tanpa memperhatikan hak distribusinya.

## Sebelum mengirim

- [ ] Isi nama anggota pertama, afiliasi dan email asli; kompilasi ulang PDF/slide setelah perubahan identitas.
- [ ] Pastikan kontribusi tiap anggota memiliki riwayat commit autentik dan versi terbaru tersedia pada repo.
- [ ] Pastikan dosen dapat membuka tautan dan menemukan semua deliverable final.
- [ ] Latih presentasi 15 menit dan siapkan 5 menit tanya jawab.
- [ ] Kirim satu submission per kelompok melalui LMS; status pengiriman belum diverifikasi oleh agen.
- [ ] Untuk proposal/progress report, gunakan versi/commit yang benar-benar diserahkan; laporan final tidak membuktikan riwayat pengumpulan awal.

Gate publikasi lama masih memiliki pemeriksaan provenance yang belum selaras
dengan koreksi top-group D-40. Itu dicatat terpisah dari kepatuhan jumlah paper
dan dataset; jangan menyimpulkan semua hasil salah atau paket sudah siap hanya
berdasarkan satu gate. Bukti audit final terbaru ada pada `TASKS.md`.
