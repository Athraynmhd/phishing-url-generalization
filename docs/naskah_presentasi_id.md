# Naskah Presentasi (Bahasa Indonesia, 10 menit)

Pasangan dari `slides/slides_id.pdf`. Pembicara 1 membawakan slide 1–6, Pembicara 2 slide 7–14 (masing-masing ±5 menit, sekitar 700 kata; pangkas sedikit bila latihan lewat 5 menit).
Angka di naskah ini disalin dari slide. Slide mengambilnya dari makro hasil yang sama dengan paper. Bila paper dibuat ulang, cocokkan lagi angkanya.

Tips: jangan membaca kata per kata. Pahami intinya, lalu ucapkan dengan gaya sendiri. Teks dalam *[kurung miring]* adalah petunjuk gerak, bukan untuk diucapkan.

---

## PEMBICARA 1 (±5 menit)

### Slide 1 — Judul (±20 detik)

Selamat pagi/siang, Bapak/Ibu dan teman-teman. Kami akan mempresentasikan proyek kami: transfer asimetris, isyarat yang berbalik, dan batas seleksi fitur DA-GAFS untuk mendeteksi URL phishing lintas sumber. Singkatnya, kami menguji apakah detektor URL phishing tetap bekerja saat dipakai di sumber data lain. Saya [nama] akan membuka bagian latar belakang dan metode, lalu dilanjutkan oleh [nama] untuk hasil dan kesimpulan.

### Slide 2 — Motivasi dan pertanyaan penelitian (±1 menit)

Bayangkan ada filter yang bisa langsung bilang "link ini berbahaya" hanya dari tulisan URL-nya, tanpa harus membuka halamannya. Itu cepat dan aman, karena kita tidak perlu menyentuh situs yang mungkin jahat.

Masalahnya, model seperti ini biasanya dilatih dengan satu kumpulan data, lalu dipakai di dunia nyata yang datanya berbeda. Kebanyakan paper melaporkan akurasi yang tinggi, tapi hanya diuji di dalam kumpulan data yang sama. Ibaratnya murid yang hafal soal latihan, tapi belum tentu bisa mengerjakan soal ujian dari sekolah lain.

Jadi pertanyaan utama kami: ciri-ciri URL mana yang tetap berguna saat pindah ke kumpulan data lain?

*[Tunjuk tabel]* Kami membaginya jadi dua tahap. Tahap pertama sangat ketat: model hanya belajar dari satu sumber, lalu diuji sekali saja. Di sini ada RQ1 sampai RQ4: seberapa besar penurunannya, apakah cara memilih fitur yang "stabil" lebih baik, berapa penghematan waktunya, dan fitur apa yang diandalkan model. Tahap kedua bersifat eksploratif: kami mencari tahu kenapa model gagal, dan mencoba metode kami sendiri, DA-GAFS.

### Slide 3 — Penelitian terkait dan celah (±1 menit)

Proyek kami bertumpu pada dua paper utama.

Pertama, Sánchez-Paniagua dan kawan-kawan tahun 2022. Mereka membandingkan beberapa algoritma, termasuk Random Forest dan LightGBM. Dua algoritma inilah yang kami pakai sebagai pembanding.

Kedua, Rashid dan kawan-kawan tahun 2024. Mereka sudah menguji model antar-dataset, tapi memakai data target untuk menyesuaikan model. Dataset kedua kami, HP, juga berasal dari sumber yang mereka pakai.

Ada juga penelitian terbaru yang membahas kestabilan fitur antar-dataset, dan itu menginspirasi DA-GAFS.

*[Tunjuk kotak Celah]* Celah yang kami isi: kalau kita hanya punya data dari satu sumber, apakah memilih fitur yang "stabil" membantu, dengan jumlah fitur yang sama? Satu hal penting lagi: banyak penelitian membagi data secara acak per URL. Akibatnya, URL dari situs yang sama bisa ada di data latih dan data uji sekaligus, sehingga hasilnya terlihat lebih bagus dari kenyataan. Kami membagi data per domain supaya itu tidak terjadi.

### Slide 4 — Data (±50 detik)

Kami memakai dua kumpulan data publik. EBBU-2017 berisi sekitar 73 ribu URL, dan HP berisi sekitar 92 ribu URL.

Sebelum dipakai, datanya kami bersihkan: URL dirapikan secara offline, tanpa pernah membuka link-nya, lalu duplikat dihapus. Kami juga menemukan 692 domain yang muncul di kedua dataset. Supaya adil, domain-domain itu kami buang dari keduanya. Setelah bersih, tersisa sekitar 47 ribu URL di EBBU dan 75 ribu di HP.

Terakhir, data dibagi menjadi tiga bagian: 60 persen untuk melatih, 20 persen untuk menyetel, dan 20 persen untuk ujian akhir. Satu domain hanya boleh ada di satu bagian.

### Slide 5 — Metode (±1 menit)

*[Ikuti panah di diagram]* Alurnya begini. Dari setiap URL kami ambil 37 ciri sederhana, misalnya panjang URL, jumlah titik, jumlah subdomain, dan apakah memakai HTTPS.

Lalu kami ukur seberapa penting setiap fitur dengan cara mengacak satu fitur dan melihat seberapa besar model jadi salah. Dari situ ada dua cara memilih fitur. MEAN-PI memilih fitur yang rata-rata paling penting. STABLE-PI memilih fitur yang konsisten masuk 12 besar di berbagai potongan data.

Agar perbandingannya adil, keduanya kami bandingkan dengan jumlah fitur yang sama persis. Jadi yang dibandingkan memang cara memilihnya, bukan banyaknya fitur.

Modelnya Random Forest dan LightGBM, masing-masing dengan tiga seed. Yang paling penting: sebelum data ujian dibuka, semua kode, pengaturan, dan model kami "kunci" dengan sidik digital (hash). Jadi kami tidak bisa mengubah apa pun setelah melihat hasil ujian.

### Slide 6 — DA-GAFS (±1 menit)

Di tahap kedua, kami mencoba metode kami sendiri, DA-GAFS. Ada lima komponen.

C1 melihat fitur mana yang stabil di kedua dataset. C2 memeriksa arah: apakah suatu ciri berarti "phishing" di satu dataset tapi justru berarti "aman" di dataset lain. Kalau arahnya berlawanan, fitur itu diturunkan peringkatnya. C3 menggabungkan keduanya menjadi satu peringkat. C4 memilih jumlah fitur paling hemat yang hasilnya masih hampir sama bagusnya. C5 memilih kombinasi model yang paling hemat.

*[Tunjuk kotak merah]* Satu catatan jujur: DA-GAFS memakai label dari kedua dataset untuk memilih fitur, jadi ini bukan transfer murni. Data ujian akhir tidak pernah dipakai di tahap ini.

Selanjutnya, [nama Pembicara 2] akan menjelaskan hasilnya.

---

## PEMBICARA 2 (±5 menit)

### Slide 7 — RQ1: transfer tidak simetris (±50 detik)

Terima kasih. Hasil pertama: kemampuan model berpindah dataset itu tidak sama ke dua arah.

*[Tunjuk grafik]* Model yang dilatih di EBBU lalu diuji di HP, skor F1-nya malah naik, dari 0,902 menjadi 0,922. Tapi jangan langsung senang. HP punya lebih banyak URL phishing, jadi lebih mudah mendapat skor tinggi. Setelah kami koreksi efek itu, hasilnya hampir sama: 0,683 dan 0,684. Jadi kenaikannya sebagian besar efek komposisi data, bukan modelnya yang makin pintar.

Arah sebaliknya jauh lebih berat. Model dari HP turun dari 0,958 menjadi 0,790 saat diuji di EBBU, turun hampir 17 poin.

### Slide 8 — RQ2: stabilitas hanya membantu sedikit (±50 detik)

Apakah memilih fitur yang stabil membantu? Di arah yang sulit, HP ke EBBU, ya: STABLE-PI lebih baik sekitar 0,06 sampai 0,08 poin F1. Di arah sebaliknya, tidak ada bedanya.

Tapi setelah kami telusuri, *[tunjuk tabel]* kedua cara itu ternyata hanya berbeda satu fitur. Lalu kami bandingkan dengan tebakan paling malas: anggap semua URL phishing. Tebakan itu sudah mendapat F1 0,689. MEAN-PI berada di bawahnya, dan STABLE-PI hanya sedikit di atasnya. Memakai semua 37 fitur tetap yang terbaik.

### Slide 9 — RQ3 dan RQ4: biaya dan atribusi (±40 detik)

Soal kecepatan, *[tunjuk kiri]* memakai lebih sedikit fitur memang sedikit lebih hemat, tapi kecil sekali, hanya puluhan mikrodetik per URL saat diproses sekaligus banyak. Untuk satu URL, pengukurannya naik-turun, jadi tidak bisa dijadikan klaim kuat.

*[Tunjuk kanan]* Soal fitur yang diandalkan model, kami pakai SHAP. Di EBBU, model paling bergantung pada jumlah subdomain, jumlah garis miring, dan HTTPS. Di HP, pada panjang host, jumlah subdomain, dan jumlah titik. Ini hanya gambaran perilaku model, bukan bukti sebab-akibat.

### Slide 10 — RQ5: mengapa transfer gagal (±50 detik)

Lalu kenapa model gagal saat pindah dataset? Kami menemukan dua hal.

Pertama, satu aturan super sederhana, "kalau tidak pakai HTTPS, berarti phishing", sudah mendapat F1 0,874 di HP. Artinya sebagian keberhasilan model datang dari kebiasaan cara data itu dikumpulkan, bukan dari ciri phishing yang sesungguhnya.

Kedua, *[tunjuk grafik]* ada 3 dari 14 fitur yang artinya berbalik. Contohnya jumlah subdomain: di EBBU, URL aman justru punya lebih banyak subdomain, sedangkan di HP yang lebih banyak subdomain adalah phishing. Model yang belajar dari satu dataset akan tertipu di dataset lainnya. Misalnya, model dari EBBU melewatkan 57 persen phishing yang memakai HTTPS. Tapi ini hanya menjelaskan sebagian kesalahan, tidak semuanya.

### Slide 11 — RQ6: DA-GAFS (±50 detik)

Bagaimana dengan DA-GAFS? *[Tunjuk tabel]* DA-GAFS menyimpan 35 dari 37 fitur, dan hasilnya hampir sama dengan memakai semua fitur, selisihnya kurang dari 0,01. Jadi tidak ada keunggulan yang jelas.

Lalu kami coba pembanding yang lebih adil. Label dari kedua dataset itu kami pakai bukan untuk memilih fitur, tapi untuk langsung melatih satu model gabungan. Hasilnya jauh lebih baik: F1 0,900 di EBBU dan 0,951 di HP. Pelajarannya: kalau kita punya data berlabel dari target, lebih baik dipakai untuk melatih model daripada untuk memilih fitur.

Ada juga temuan kecil: subset 12 fitur, XS-I, butuh sekitar setengah waktu ekstraksi. Tapi ini ditemukan setelah melihat hasil, jadi perlu diuji ulang.

### Slide 12 — Diskusi dan pekerjaan lanjutan (±40 detik)

Apakah tujuan kami tercapai? Sebagian. Seleksi fitur yang stabil hanya membantu di satu arah, dan tidak ada subset kecil yang bisa menyamai 37 fitur. Kalau mengulang proyek ini, kami akan menyiapkan baseline sederhana sejak awal dan menguji beberapa pembagian data, bukan hanya satu.

Untuk ke depan: ulangi pembagian data dengan protokol baru, perbaiki cara memeriksa arah fitur supaya per kelompok data, dan coba menyesuaikan ambang tanpa label target.

### Slide 13 — Kesimpulan (±40 detik)

Sebagai penutup, ada empat hal. Satu, perpindahan antar-dataset tidak simetris, dan kenaikan ke HP sebagian besar karena komposisi data. Dua, seleksi fitur yang stabil hanya membantu lewat satu fitur, dan semua fitur tetap terbaik. Tiga, sebagian ciri seperti HTTPS dan jumlah subdomain adalah jejak cara data dikumpulkan, dan bisa berbalik arti. Empat, DA-GAFS tidak unggul jelas; melatih langsung dengan data kedua sumber jauh lebih efektif.

Semua kesimpulan ini terbatas pada dua dataset yang kami uji.

### Slide 14 — Terima kasih (±10 detik)

Terima kasih. Kami siap menjawab pertanyaan.

---

## Cadangan untuk tanya jawab

| Kemungkinan pertanyaan | Slide cadangan | Jawaban singkat |
|---|---|---|
| "Bagaimana memastikan tidak curang di data uji?" | Kontrol protokol | Data uji dikunci, hanya dibaca sekali oleh evaluator; semua dikunci dengan hash sebelum ujian. |
| "Baseline-nya apa saja?" | Baseline dan ablasi HTTPS | LogReg dan aturan HTTPS. LogReg bisa mengurutkan skor dengan baik, tapi ambangnya tidak cocok di dataset lain. |
| "Kesalahan model paling banyak di mana?" | Analisis error | Phishing HTTPS dan URL dengan pola subdomain yang berbalik. |
| "Kenapa DA-GAFS tidak menang?" | DA-GAFS C1–C2 dan C4 | Gerbang arah praktis hanya membuang satu fitur yang tidak penting; label lebih berguna untuk melatih. |

Jawaban lebih lengkap ada di `docs/defense_qa.md`.
