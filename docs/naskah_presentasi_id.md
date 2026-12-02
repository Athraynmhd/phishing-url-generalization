# Naskah Presentasi (Bahasa Indonesia, 10 menit)

Pasangan dari `slides/slides_id.pdf` (berakhir di Kesimpulan); slide cadangan untuk tanya jawab ada terpisah di `slides/slides_id_cadangan.pdf`. Pembicara 1 membawakan slide 1–6, Pembicara 2 slide 7–14 (masing-masing ±5 menit).
Angka di naskah ini disalin dari slide. Slide mengambilnya dari makro hasil yang sama dengan paper. Bila paper dibuat ulang, cocokkan lagi angkanya.

Gaya bahasa sengaja dibuat seperti ngobrol biasa. Tidak perlu hafal kata per kata; yang penting alurnya nyambung. Teks dalam *[kurung miring]* adalah petunjuk gerak, bukan untuk diucapkan.

---

## PEMBICARA 1 (±5 menit)

### Slide 1 — Judul (±15 detik)

Selamat pagi Bapak/Ibu dan teman-teman. Jadi project kami ini intinya mau ngecek, detektor URL phishing itu masih kepake atau nggak kalau datanya dari tempat lain. Saya [nama] bahas awalnya dulu ya, sampai metode, nanti hasilnya dilanjut sama [nama].

### Slide 2 — Motivasi dan pertanyaan penelitian (±55 detik)

Jadi ada filter yang cuma ngelihat tulisan link-nya aja, terus bisa langsung nentuin link itu bahaya atau nggak, tanpa harus buka halamannya. Jadi cepet, dan aman juga.

Cuma masalahnya, model kayak gitu biasanya dilatih pakai satu dataset aja, terus dipakainya di dunia nyata yang datanya udah beda lagi. Dan kebanyakan paper ngetesnya di dataset yang sama juga. Jadi kayak anak yang hafal soal latihan, tapi pas dikasih soal dari sekolah lain, belum tentu bisa.

Dari situ pertanyaan kami, ciri URL yang mana yang tetep kepake kalau pindah dataset?

*[Tunjuk tabel]* Kami bikin dua tahap. Yang pertama itu cukup ketat, modelnya cuma boleh belajar dari satu sumber, terus ujiannya cuma sekali. Itu RQ1 sampai RQ4, intinya turunnya seberapa, fitur yang stabil ngaruh nggak, hemat waktunya berapa, sama modelnya ngandelin apa. Tahap kedua lebih ke nyari tahu kenapa modelnya gagal, terus kami coba metode kami sendiri, namanya DA-GAFS.

### Slide 3 — Penelitian terkait dan celah (±50 detik)

Kami pegangannya ke dua paper. Yang pertama Sánchez-Paniagua, 2022, mereka nyoba banyak algoritma, salah satunya Random Forest sama LightGBM, nah dua itu yang kami ambil buat pembanding. Yang kedua Rashid, 2024, mereka udah nyoba antar-dataset juga, cuma mereka pakai data target buat nyesuaiin modelnya. Dataset HP kami juga asalnya dari situ.

*[Tunjuk kotak Celah]* Nah yang belum dijawab tuh gini, kalau kita cuma punya data dari satu sumber, milih fitur yang stabil itu ngebantu nggak? Terus satu lagi, banyak yang bagi datanya asal acak per URL. Jadinya URL dari situs yang sama bisa nongol di data latih sama data uji barengan, jadi hasilnya keliatan lebih bagus dari aslinya. Makanya kami bagi per domain.

### Slide 4 — Data (±45 detik)

Datanya ada dua, dua-duanya publik ya. EBBU-2017 itu kira-kira 73 ribu URL, HP sekitar 92 ribu.

Sebelum dipakai kami beresin dulu. URL-nya dirapiin, tapi offline ya, jadi link-nya nggak pernah kami buka sama sekali. Yang dobel dibuang. Terus ternyata ada 692 domain yang nongol di dua-duanya, nah itu kami buang juga dari dua dataset biar adil. Sisanya kurang lebih 47 ribu di EBBU, 75 ribu di HP.

Abis itu dibagi tiga, 60 persen buat latihan, 20 buat nyetel, 20 buat ujian akhir. Satu domain cuma boleh masuk satu bagian aja.

### Slide 5 — Metode (±55 detik)

*[Ikuti panah di diagram]* Jadi kan dari setiap URL yang ada, kami ambil 37 ciri sederhananya. Misalnya panjang URL-nya, terus jumlah titik, jumlah subdomain, sama pakai HTTPS atau nggak, gitu-gitu.

Nah terus buat tahu fitur mana yang penting, fiturnya kami acak, terus dilihat modelnya jadi banyak salah nggak. Kalau iya, berarti fitur itu penting. Dari situ ada dua cara milih. MEAN-PI ambil yang rata-ratanya paling penting, kalau STABLE-PI ambil yang sering masuk 12 besar. Terus dua-duanya kami adu dengan jumlah fitur yang sama, biar adil.

Modelnya Random Forest sama LightGBM, masing-masing tiga kali jalan. Terus yang penting, sebelum data ujian dibuka, semuanya udah kami kunci duluan, jadi nggak bisa diubah lagi setelah lihat hasilnya.

### Slide 6 — DA-GAFS (±50 detik)

Terus di tahap kedua kami coba bikin sendiri, DA-GAFS. Isinya lima bagian. C1 itu ngelihat fitur mana yang stabil di dua dataset. C2 ngecek arahnya, misal ciri ini di satu dataset artinya phishing, tapi di dataset lain malah aman, kalau kebalik, peringkatnya diturunin. C3 gabungin yang tadi, C4 nyari jumlah fitur yang paling hemat, terus C5 milih kombinasi model yang paling hemat juga.

*[Tunjuk kotak merah]* Perlu dicatat, DA-GAFS ini pakai label dari dua dataset buat milih fiturnya. Jadi bukan transfer yang murni. Data ujiannya tetap nggak kami pakai di tahap ini.

Oke, hasilnya nanti dijelasin sama [nama Pembicara 2].

---

## PEMBICARA 2 (±5 menit)

### Slide 7 — RQ1: transfer tidak simetris (±40 detik)

Oke makasih. Jadi yang pertama, ternyata pindah dataset itu nggak sama ke dua arah.

*[Tunjuk grafik]* Model dari EBBU yang dites ke HP, F1-nya malah naik, dari 0,902 ke 0,922. Tapi HP itu phishing-nya lebih banyak, jadi memang lebih gampang dapet skor tinggi. Setelah kami koreksi, hasilnya hampir sama, 0,683 sama 0,684. Nah kalau dibalik, dari HP ke EBBU, turunnya cukup jauh, dari 0,958 ke 0,790, hampir 17 poin.

### Slide 8 — RQ2: stabilitas hanya membantu sedikit (±40 detik)

Terus fitur yang stabil ngebantu nggak? Di arah yang susah, HP ke EBBU, ngebantu sedikit, STABLE-PI lebih bagus sekitar 0,06 sampai 0,08. Arah satunya sama aja.

Tapi setelah kami lihat lebih dalam, *[tunjuk tabel]* dua cara ini ternyata cuma beda satu fitur. Terus kalau kita tebak semua URL itu phishing, itu aja udah dapet 0,689. MEAN-PI di bawahnya, STABLE-PI cuma sedikit di atasnya. Jadi tetap, pakai semua 37 fitur yang paling bagus.

### Slide 9 — RQ3 dan RQ4: biaya dan atribusi (±30 detik)

*[Tunjuk kiri]* Soal kecepatan, fitur yang lebih sedikit memang lebih hemat, tapi cuma puluhan mikrodetik per URL, dan kalau diukur satu per satu hasilnya naik turun. *[Tunjuk kanan]* Terus kami lihat pakai SHAP, model EBBU paling ngandelin jumlah subdomain, garis miring, sama HTTPS. Model HP ngandelin panjang host, subdomain, sama jumlah titik. Tapi ini cuma gambaran ya, bukan sebab-akibat.

### Slide 10 — RQ5: mengapa transfer gagal (±40 detik)

Terus kenapa modelnya gagal? Pertama, aturan yang sangat sederhana, "nggak pakai HTTPS berarti phishing", itu aja udah dapet 0,874 di HP. Kedua, *[tunjuk grafik]* ada 3 dari 14 fitur yang artinya kebalik. Contohnya subdomain, di EBBU yang subdomainnya banyak malah yang aman, di HP malah phishing. Makanya model dari EBBU sampai melewatkan 57 persen phishing yang pakai HTTPS. Tapi ini baru menjelaskan sebagian kesalahannya, belum semuanya.

### Slide 11 — RQ6: DA-GAFS (±40 detik)

*[Tunjuk tabel]* Terus DA-GAFS gimana? Dia nyimpen 35 dari 37 fitur, hasilnya hampir sama dengan pakai semua fitur, bedanya nggak sampai 0,01. Jadi belum kelihatan keunggulannya.

Terus kami coba, label dari dua dataset itu langsung dipakai buat melatih satu model gabungan. Hasilnya jauh lebih bagus, 0,900 di EBBU, 0,951 di HP. Jadi intinya, kalau punya data berlabel dari target, mending dipakai buat latihan aja, bukan buat milih fitur.

### Slide 12 — Diskusi (±45 detik)

Terus kenapa hasilnya bisa begini? *[Tunjuk kotak kiri]* Soalnya dua dataset ini ngumpulinnya beda cara. URL aman di HP itu kebanyakan situs terkenal yang udah HTTPS, sedangkan phishing di EBBU hampir nggak pernah pakai HTTPS. Jadi modelnya sebagian belajar "cara datanya dikumpulin", bukan beneran ciri phishing. Dan seleksi fitur yang cuma lihat satu dataset memang nggak bisa nangkep ciri yang artinya kebalik itu.

*[Tunjuk kotak kanan]* Apakah tujuannya tercapai? Sebagian. Stabilitas cuma ngebantu satu arah, dan nggak ada fitur sedikit yang bisa nyamain 37 fitur.

*[Tunjuk kotak bawah]* Kalau diulang, kami bakal siapin pembanding yang simpel sama bandingin isi dua dataset dari awal dulu.

### Slide 13 — Pekerjaan lanjutan (±30 detik)

Ke depannya, pertama pengen ulang bagi datanya beberapa kali, biar tahu hasilnya bergantung atau nggak sama satu pembagian. Terus ngecek arah fitur per kelompok data, nyetel ambangnya tanpa label target, sama nyiapin pembanding yang adil dari awal. Waktu juga mau diukur ulang biar lebih teliti.

### Slide 14 — Kesimpulan dan penutup (±40 detik)

Jadi kalau diringkas ada empat. Satu, pindah dataset itu nggak sama ke dua arah, dan naik ke HP itu lebih karena isi datanya. Dua, fitur stabil cuma ngebantu lewat satu fitur, semua fitur tetep paling bagus. Tiga, HTTPS sama subdomain itu sebenernya jejak cara datanya dikumpulin, dan artinya bisa kebalik. Empat, DA-GAFS belum unggul, melatih langsung pakai data dua sumber jauh lebih efektif. Tapi ini cuma buat dua dataset yang kami coba ya. Itu saja dari kami, terima kasih. Silakan kalau ada pertanyaan.

---

## Cadangan untuk tanya jawab

Buka `slides/slides_id_cadangan.pdf` bila pertanyaannya butuh slide pendukung.

| Kemungkinan pertanyaan | Slide cadangan | Jawaban singkat |
|---|---|---|
| "Bagaimana memastikan tidak curang di data uji?" | Kontrol protokol | Data uji dikunci, hanya dibaca sekali oleh evaluator; semua dikunci dengan hash sebelum ujian. |
| "Baseline-nya apa saja?" | Baseline dan ablasi HTTPS | LogReg dan aturan HTTPS. LogReg bisa mengurutkan skor dengan baik, tapi ambangnya tidak cocok di dataset lain. |
| "Kesalahan model paling banyak di mana?" | Analisis error | Phishing HTTPS dan URL dengan pola subdomain yang berbalik. |
| "Kenapa DA-GAFS tidak menang?" | DA-GAFS C1–C2 dan C4 | Gerbang arah praktis hanya membuang satu fitur yang tidak penting; label lebih berguna untuk melatih. |
| "Subset 12 fitur (XS-I) bagaimana?" | RQ6 (tabel) | Butuh sekitar setengah waktu ekstraksi, tapi ditemukan setelah melihat hasil (post-hoc), jadi perlu diuji ulang. |

Jawaban lebih lengkap ada di `docs/defense_qa.md`.
