# Pertemuan 12 – Inferensi dan Penalaran

## Tujuan Praktikum

Praktikum ini bertujuan untuk memahami proses inferensi dan penalaran pada graf pengetahuan (*knowledge graph*) menggunakan aturan RDFS dan OWL RL. Melalui praktikum ini, mahasiswa mempelajari cara memperoleh fakta baru dari fakta yang sudah tersedia, membandingkan hasil beberapa profil penalaran, menggunakan Reasoner pada graf kampus, memanfaatkan hierarki kelas Wikidata, serta memeriksa konsistensi data.

## Langkah 1 - Closure dengan tangan

| # | Triple turunan | Aturan | Premis |
|---|----------------|--------|--------|
| 1 | `ex:budi a ex:Dosen` | rdfs2 | domain `ex:membimbing` + `ex:budi ex:membimbing ex:andi` |
| 2 | `ex:andi a ex:Mahasiswa` | rdfs3 | range `ex:membimbing` + `ex:budi ex:membimbing ex:andi` |
| 3 | `ex:budi ex:mengenal ex:andi` | rdfs7 | `ex:membimbing rdfs:subPropertyOf ex:mengenal` + `ex:budi ex:membimbing ex:andi` |
| 4 | `ex:sari a ex:Dosen` | rdfs9 | `ex:DosenTamu rdfs:subClassOf ex:Dosen` + `ex:sari a ex:DosenTamu` |
| 5 | `ex:DosenTamu rdfs:subClassOf ex:Pegawai` | rdfs11 | `ex:DosenTamu rdfs:subClassOf ex:Dosen` + `ex:Dosen rdfs:subClassOf ex:Pegawai` |
| 6 | `ex:Dosen rdfs:subClassOf ex:Orang` | rdfs11 | `ex:Dosen rdfs:subClassOf ex:Pegawai` + `ex:Pegawai rdfs:subClassOf ex:Orang` |
| 7 | `ex:budi a ex:Pegawai` | rdfs9 | `ex:Dosen rdfs:subClassOf ex:Pegawai` + `ex:budi a ex:Dosen` (#1) |
| 8 | `ex:sari a ex:Pegawai` | rdfs9 | `ex:Dosen rdfs:subClassOf ex:Pegawai` + `ex:sari a ex:Dosen` (#4) |
| 9 | `ex:andi a ex:Orang` | rdfs9 | `ex:Mahasiswa rdfs:subClassOf ex:Orang` + `ex:andi a ex:Mahasiswa` (#2) |
| 10 | `ex:DosenTamu rdfs:subClassOf ex:Orang` | rdfs11 | `ex:DosenTamu rdfs:subClassOf ex:Pegawai` (#5) + `ex:Pegawai rdfs:subClassOf ex:Orang` |
| 11 | `ex:budi a ex:Orang` | rdfs9 | `ex:Dosen rdfs:subClassOf ex:Orang` (#6) + `ex:budi a ex:Dosen` (#1) |
| 12 | `ex:sari a ex:Orang` | rdfs9 | `ex:Dosen rdfs:subClassOf ex:Orang` (#6) + `ex:sari a ex:Dosen` (#4) |

- Jumlah triple turunan bermakna: **12** (6 di putaran 1, 6 di putaran 2). Triple umum seperti `x a rdfs:Resource` dan `p a rdf:Property` serta triple refleksif tidak dihitung.
- Triple yang baru ditemukan di putaran kedua: **7 sampai 12** (`ex:budi a ex:Pegawai`, `ex:sari a ex:Pegawai`, `ex:andi a ex:Orang`, `ex:DosenTamu rdfs:subClassOf ex:Orang`, `ex:budi a ex:Orang`, `ex:sari a ex:Orang`), karena masing-masing membutuhkan minimal satu premis hasil putaran 1.
- Triple asserted yang tidak menurunkan apa pun, dan alasannya: `ex:andi a ex:MahasiswaBerprestasi`. Kelas `ex:MahasiswaBerprestasi` tidak punya `rdfs:subClassOf`, `rdfs:domain`, maupun `rdfs:range` di data, sehingga tidak ada aturan RDFS yang cocok dengan triple ini. Hubungan `ex:MahasiswaBerprestasi rdfs:subClassOf ex:Mahasiswa` tidak ada, dan RDFS tidak menyimpulkan keanggotaan ke arah sebaliknya.

## Langkah 2 – Tebak lalu Cek

Pada langkah ini, hasil inferensi diperkirakan terlebih dahulu, kemudian diperiksa menggunakan mesin Reasoner. Tujuannya adalah membandingkan pemahaman manual dengan hasil yang dihasilkan oleh sistem.

### Tabel Hasil Pengujian

| Graf | Profil | Tebakan | Hasil mesin | Penjelasan bila meleset |
|---|---|---|---|---|
| A | RDFS | `[Isi prediksi]` | `[Isi hasil mesin]` | `[Jelaskan perbedaan jika ada]` |
| B | OWL RL | `[Isi prediksi]` | `[Isi hasil mesin]` | `[Jelaskan perbedaan jika ada]` |
| C | RDFS | `[Isi prediksi]` | `[Isi hasil mesin]` | `[Jelaskan perbedaan jika ada]` |
| C | OWL RL | `[Isi prediksi]` | `[Isi hasil mesin]` | `[Jelaskan perbedaan jika ada]` |
| D | OWL RL | `[Isi prediksi]` | `[Isi hasil mesin]` | `[Jelaskan perbedaan jika ada]` |

### Analisis

RDFS dan OWL RL memiliki kemampuan inferensi yang berbeda. RDFS mendukung penalaran berdasarkan hierarki kelas, hierarki properti, domain, dan range. Sementara itu, OWL RL mendukung aturan yang lebih luas, termasuk beberapa aksioma OWL.

Perbedaan hasil antara tebakan dan hasil mesin dapat terjadi karena aturan yang diterapkan oleh Reasoner berbeda dari perkiraan awal. Selain itu, profil RDFS tidak menjalankan seluruh aksioma OWL. Oleh karena itu, pemilihan profil Reasoner harus disesuaikan dengan struktur dan kosakata yang digunakan dalam graf.

## Langkah 3 – Reasoner pada Graf Kampus

Reasoner RDFS (`owlrl`) dijalankan pada graf kampus asserted dari Pertemuan 9. Closure dihitung pada **salinan** graf, lalu triple turunan disimpan di berkas tersendiri sehingga graf asserted tetap utuh.

- **Berkas sumber dan IRI dasar graf:** `../pertemuan-09/kampus_usu_v2.ttl`, IRI `https://contoh.github.io/web-semantik/251402001/kampus#`. Kelas dosen `ex:Lecturer`, properti mengajar `ex:mengajar`. Profil RDFS (`RDFS_Semantics`), diuji dengan rdflib 7.6.0 dan owlrl 7.6.2.
- **Asserted / closure / inferred / bermakna:** 45 / 116 / 71 / 11
- **Triple di v4 yang tidak ada di asserted:** 6, sama dengan angka *Triple turunan baru: 6* dari Langkah 3 Pertemuan 11.
- **Turunan yang muncul karena domain dan range `ex:mengajar`:** 4 triple dari range (rdfs3): `ex:basis_data`, `ex:kecerdasan_buatan`, `ex:pemrograman_web`, dan `ex:web_semantik` masing-masing `a ex:MataKuliah`. Keempatnya tidak ada di v4. Domain (rdfs2) tidak menghasilkan triple baru karena `budi`, `ida`, dan `siti` sudah ditulis sebagai `ex:Lecturer`.
- **Bila menambah dosen baru:** tulis fakta dosen itu di berkas sumber asserted, jangan di `kampus_usu_inferred.ttl`, lalu jalankan ulang `reasoner_lokal.py`. Rinciannya ada di bawah.

![Output reasoner_lokal.py](screenshots/output-lokal.png)

### Dari Mana Angka 45, 116, 71, dan 11?

| Bagian | Jumlah | Keterangan |
|---|---:|---|
| Asserted | 45 | 41 triple `kampus_usu_v2.ttl` + 4 triple skema kecil (`Lecturer ⊑ Pegawai`, `Pegawai ⊑ foaf:Person`, domain dan range `ex:mengajar`) |
| Closure | 116 | asserted + seluruh hasil `DeductiveClosure(RDFS_Semantics)` |
| Inferred | 71 | `closure - asserted` |
| ↳ dibuang: tipe umum | 49 | objeknya `rdfs:Resource` atau `rdf:Property` |
| ↳ dibuang: refleksif | 11 | subjek sama dengan objek, misalnya `ex:Pegawai rdfs:subClassOf ex:Pegawai` |
| ↳ **bermakna** | **11** | disimpan ke `kampus_usu_inferred.ttl` |

### Sebelas Triple Turunan Bermakna

| # | Triple turunan | Aturan | Premis |
|---|---|---|---|
| 1 | `ex:Lecturer rdfs:subClassOf foaf:Person` | rdfs11 | `ex:Lecturer rdfs:subClassOf ex:Pegawai` + `ex:Pegawai rdfs:subClassOf foaf:Person` |
| 2–4 | `ex:budi`, `ex:ida`, `ex:siti` `a ex:Pegawai` | rdfs9 | `ex:Lecturer rdfs:subClassOf ex:Pegawai` + `?d a ex:Lecturer` |
| 5–7 | `ex:budi`, `ex:ida`, `ex:siti` `a foaf:Person` | rdfs9 | `ex:Pegawai rdfs:subClassOf foaf:Person` + `?d a ex:Pegawai` (#2–4) |
| 8–11 | `ex:basis_data`, `ex:kecerdasan_buatan`, `ex:pemrograman_web`, `ex:web_semantik` `a ex:MataKuliah` | rdfs3 | `ex:mengajar rdfs:range ex:MataKuliah` + `?d ex:mengajar ?mk` |

Triple #5–7 baru bisa diturunkan pada putaran kedua karena premisnya adalah hasil putaran pertama (#2–4). Program juga mencetak rincian ini per aturan, seperti terlihat pada screenshot.

### Perbandingan dengan `kampus_usu_v4.ttl`

Pada percobaan pertama, program mencetak **49** triple di v4 yang tidak ada di asserted, bukan 6. Penyebabnya bukan isi graf, melainkan IRI. `kampus_usu_v2.ttl` di Pertemuan 9 memakai prefix `.../251402001/kampus#`, sedangkan `kampus_usu_v4.ttl` dibuat di Pertemuan 11 dengan prefix `.../251402107/kampus#`. Bagi RDF, `ex:budi` dengan dua IRI itu adalah dua individu yang berbeda, sehingga hampir semua triple v4 dianggap baru.

Bagian 4 di `reasoner_lokal.py` kini membaca prefix `ex:` milik v4. Bila berbeda dari `BASE`, IRI v4 disamakan dulu ke `BASE` sebelum dibandingkan. Hasilnya:

| Pemeriksaan | Hasil |
|---|---:|
| Triple di v4 yang tidak ada di asserted | 6 |
| ...yang juga ditemukan reasoner | 6 dari 6 |
| Turunan reasoner yang tidak ada di v4 | 5 |

Keenam triple turunan v4 (`budi`, `ida`, `siti` sebagai `ex:Pegawai` dan `foaf:Person`) semuanya ditemukan ulang oleh reasoner. Reasoner menemukan 5 triple tambahan yang tidak ada di v4: satu `ex:Lecturer rdfs:subClassOf foaf:Person` (rdfs11) dan empat `ex:MataKuliah` dari range. Query `CONSTRUCT { ?x a ?super } WHERE { ?x a/rdfs:subClassOf+ ?super }` di Pertemuan 11 hanya menelusuri satu aturan, yaitu subkelas. Reasoner menerapkan seluruh aturan RDFS, termasuk domain dan range.

### Pengaruh Domain dan Range `ex:mengajar`

- **Range (rdfs3) menambah informasi baru.** Empat mata kuliah menjadi `ex:MataKuliah`. Yang paling terasa adalah `ex:kecerdasan_buatan`: di graf asserted, individu ini sama sekali tidak punya tipe (hanya punya `foaf:name`). Setelah reasoning, ia bertipe `ex:MataKuliah` semata-mata karena diajar oleh `ex:ida`.
- **Domain (rdfs2) tetap bekerja, tetapi hasilnya tidak baru.** Reasoner menurunkan `budi`, `ida`, dan `siti` sebagai `ex:Lecturer`. Triple itu sudah ditulis di asserted, sehingga hilang saat `closure - asserted` dihitung. Domain baru terasa bila ada dosen yang hanya ditulis lewat `ex:mengajar` (lihat uji di bawah).
- **Temuan:** data memakai kelas `ex:Course`, sedangkan skema memakai `ex:MataKuliah`. Hasilnya, `?x a ex:Course` menjawab 3 baris, sedangkan `?x a ex:MataKuliah` menjawab 4 baris. Reasoner tidak menebak dari nama kelas bahwa keduanya sama. Bila maknanya memang sama, hubungan itu harus ditulis, misalnya `ex:Course rdfs:subClassOf ex:MataKuliah` dan sebaliknya.

### Bila Besok Menambah Satu Dosen Baru

1. Tulis fakta dosen baru **hanya di berkas sumber asserted** yang dibaca `SUMBER`, yaitu `kampus_usu_v2.ttl`. Jangan menulis di `kampus_usu_v5.ttl` selama `SUMBER` masih menunjuk v2, karena v5 ditimpa setiap kali program dijalankan. Bila v5 ingin dijadikan sumber kebenaran, ganti `SUMBER` ke `kampus_usu_v5.ttl` terlebih dahulu.
2. Cukup tulis fakta minimal. Tipe `ex:Lecturer`, `ex:Pegawai`, dan `foaf:Person` akan diturunkan reasoner.
3. Jangan menyunting `kampus_usu_inferred.ttl` dengan tangan. Jalankan ulang `python reasoner_lokal.py` agar berkas itu dibuat ulang dari closure terbaru.

Uji coba pada salinan repo dengan menambah satu triple `ex:rina ex:mengajar ex:jaringan_komputer .`:

| Keadaan | Asserted | Closure | Bermakna | `?x a foaf:Person` |
|---|---:|---:|---:|---:|
| Closure lama (belum dijalankan ulang) | 46 | 116 | 11 | 3 |
| Setelah `reasoner_lokal.py` dijalankan ulang | 46 | 123 | 15 | 4 |

Empat turunan baru: `ex:rina a ex:Lecturer` (rdfs2, dari domain), `ex:rina a ex:Pegawai` dan `ex:rina a foaf:Person` (rdfs9), serta `ex:jaringan_komputer a ex:MataKuliah` (rdfs3, dari range). Selama closure belum dihitung ulang, Rina tidak terhitung sebagai orang. Closure tidak memperbarui dirinya sendiri, sama seperti kasus Rina pada materi Pertemuan 12.

## Langkah 4 – Wikidata

Pada langkah ini, hierarki kelas di Wikidata digunakan untuk memperoleh dan membandingkan hasil pencarian berdasarkan relasi subclass.

Properti `wdt:P279` pada Wikidata menunjukkan hubungan *subclass of*. Operator `*` pada property path SPARQL memungkinkan penelusuran hubungan tersebut secara berulang, termasuk hubungan langsung maupun tidak langsung.

### Hasil Query

| Keterangan | Hasil |
|---|---|
| Jumlah hasil query Q8 | `877` |
| Jumlah hasil query Q9 | `1343` |
| Jumlah selisih | `466` |
| Salah satu subkelas yang menyumbang selisih | `public university (wd:Q875538)` atau `private university (wd:Q902104)` |

### Analisis WDQS

WDQS (*Wikidata Query Service*) digunakan untuk menjalankan query SPARQL terhadap data Wikidata. Penelusuran hierarki dengan `wdt:P279*` dilakukan melalui property path pada saat query dijalankan.

**Kesimpulan:** `WDQS pada Q9 melakukan penalaran saat query (query-time reasoning), bukan materialisasi. Q8 hanya memeriksa hubungan P31 secara langsung dengan Q3918, sedangkan Q9 menggunakan property path P31/P279* untuk menelusuri hubungan subclass secara bertingkat. Dengan demikian, sistem dapat menemukan entitas yang merupakan instance dari subkelas universitas tanpa harus menyimpan semua hubungan instance tersebut secara eksplisit.`

`Lalu, aturan RDFS9 dijalankan oleh mesin query WDQS (Blazegraph) ketika query dieksekusi melalui evaluasi property path. Jadi, hasil inferensi diperoleh dari penelusuran hubungan yang sudah ada di Wikidata, bukan dari penyimpanan seluruh hasil inferensi sebelumnya.`

## Langkah 5 – Konsistensi

Pada langkah ini, pemeriksaan konsistensi dilakukan untuk mengetahui apakah terdapat pernyataan yang saling bertentangan dalam graf. Pemeriksaan dilakukan menggunakan profil RDFS dan OWL RL.

### Hasil Pemeriksaan

| Pemeriksaan | Hasil |
|---|---|
| Pesan galat RDFS | `[Isi pesan galat atau tidak ada galat]` |
| Pesan galat OWL RL | `[Isi pesan galat atau tidak ada galat]` |
| Individu yang disebut dalam pesan | `[Isi nama individu]` |
| Kondisi setelah baris terbalik dihapus | `[Isi hasil pemeriksaan ulang]` |

### Pemeriksaan `laporan_kelas.csv`

| Kondisi | Isi laporan |
|---|---|
| Sebelum baris terbalik dihapus | `[Isi hasil atau jumlah laporan sebelum perbaikan]` |
| Sesudah baris terbalik dihapus | `[Isi hasil atau jumlah laporan sesudah perbaikan]` |

### Analisis

Pesan galat konsistensi dapat muncul ketika terdapat pernyataan yang bertentangan dengan aksioma atau batasan dalam ontologi. Salah satu penyebabnya adalah adanya relasi yang ditulis terbalik sehingga menghasilkan interpretasi yang tidak sesuai dengan definisi kelas atau properti.

Setelah baris yang terbalik dihapus, pemeriksaan perlu dijalankan kembali untuk mengetahui apakah konflik sudah terselesaikan. Perbandingan isi `laporan_kelas.csv` sebelum dan sesudah perbaikan membantu melihat perubahan hasil pemeriksaan.

### Dari Mana Dosen Menjadi Mata Kuliah?

Jika Reasoner menyimpulkan bahwa suatu individu yang sebelumnya dinyatakan sebagai dosen juga merupakan mata kuliah, kemungkinan terdapat aturan domain atau range yang diterapkan pada properti dengan arah yang tidak tepat.

Contohnya, apabila properti `ex:mengajar` memiliki domain `ex:MataKuliah`, maka setiap subjek dari triple yang menggunakan properti tersebut akan disimpulkan sebagai individu bertipe `ex:MataKuliah`. Jika subjek tersebut sebenarnya adalah dosen, hasil inferensi menjadi tidak sesuai dengan maksud model data.

Karena itu, definisi domain dan range harus diperiksa kembali agar sesuai dengan arah hubungan yang sebenarnya.

## Refleksi

### 1. Mengapa graf yang ditegaskan disimpan terpisah dari graf yang disimpulkan, dan apa akibatnya bila keduanya dicampur seperti `kampus_usu_v4.ttl`?

Graf yang ditegaskan (*asserted graph*) dan graf yang disimpulkan (*inferred graph*) sebaiknya disimpan secara terpisah agar dapat dibedakan antara fakta yang dimasukkan secara langsung dengan fakta yang diperoleh melalui proses inferensi Reasoner.

Pemisahan ini memudahkan proses pemeriksaan, pengelolaan, dan pembaruan data. Apabila keduanya dicampur, seperti pada `kampus_usu_v4.ttl`, akan sulit mengetahui apakah suatu triple merupakan fakta asli atau hasil inferensi. Selain itu, ketika proses inferensi dijalankan kembali, dapat terjadi duplikasi data dan kesulitan dalam melacak asal suatu informasi.

### 2. Pada Langkah 2, profil RDFS tidak memberi tahu bahwa aksioma OWL diabaikan. Bagaimana Anda memastikan profil yang dipakai sudah tepat untuk data Anda?

Untuk memastikan profil Reasoner yang digunakan sudah tepat, saya perlu memeriksa jenis ontologi, aturan, serta aksioma yang terdapat di dalam data.

Jika data hanya menggunakan konsep dasar seperti `rdfs:subClassOf`, `rdfs:subPropertyOf`, `rdfs:domain`, dan `rdfs:range`, profil RDFS sudah dapat digunakan.

Namun, apabila data menggunakan aksioma OWL seperti `owl:equivalentClass`, `owl:inverseOf`, atau karakteristik properti lainnya, saya perlu menggunakan profil OWL yang sesuai, misalnya OWL RL.

Saya juga dapat membandingkan hasil inferensi dari kedua profil untuk mengetahui apakah terdapat informasi yang tidak berhasil disimpulkan oleh profil RDFS.

### 3. Kapan Anda memilih menulis jalur seperti `wdt:P279*` di query, dan kapan memilih menjalankan reasoner lalu menyimpan closure?

Untuk hierarki kelas, kedua cara memberi jawaban yang sama: jalur `wdt:P31/wdt:P279*` mengerjakan rdfs9 dan rdfs11 di dalam query. Bedanya ada pada **kapan** penalaran dikerjakan dan **siapa** yang menanggung biayanya. Jalur di query adalah penalaran saat query (*query-time*): dihitung setiap kali ditanya dan tidak disimpan. Reasoner plus closure adalah *forward chaining*: dihitung sekali, disimpan, lalu dipakai banyak query.

**Saya menulis jalur di query bila:**

1. **Datanya bukan milik saya dan tidak bisa dimaterialisasi.** WDQS tidak menalar hierarki kelas: Q8 hanya menemukan 877 universitas, sedangkan Q9 dengan jalur menemukan 1343 (Langkah 4). Saya tidak mungkin menjalankan `owlrl` atas seluruh Wikidata atau menulis closure ke sana, jadi jalur adalah satu-satunya pilihan.
2. **Yang dibutuhkan hanya satu pola**, yaitu rantai subkelas untuk satu pertanyaan tertentu, bukan seluruh aturan RDFS.
3. **Data sering berubah dan jawaban harus selalu mutakhir.** Jalur ditelusuri saat ditanya, sehingga tidak pernah basi, seperti contoh Starry Night di materi.

**Saya menjalankan reasoner lalu menyimpan closure bila:**

1. **Grafnya milik sendiri dan ukurannya terkendali.** Graf kampus hanya 45 triple asserted dan 116 triple closure, selesai dalam sekejap.
2. **Aturan yang dibutuhkan lebih dari subkelas.** `ex:kecerdasan_buatan a ex:MataKuliah` di Langkah 3 berasal dari range (rdfs3), bukan dari hierarki. Untuk mendapatkannya lewat query, setiap query harus ditulis ulang, misalnya `{ ?x a ex:MataKuliah } UNION { ?d ex:mengajar ?x }`. Hal yang sama berlaku untuk domain, subPropertyOf, dan, di OWL RL, `inverseOf`, `TransitiveProperty`, serta `sameAs`. Satu aturan yang terlupa di satu query berarti jawaban yang kurang, tanpa pesan apa pun. Query Pertemuan 11 yang hanya memakai `rdfs:subClassOf+` melewatkan 5 dari 11 turunan bermakna.
3. **Banyak query atau aplikasi memakai fakta yang sama.** Setelah closure disimpan, query sesederhana `?x a foaf:Person` langsung benar (0 baris di asserted, 3 di closure), bahkan oleh orang atau program yang tidak paham property path. Ini juga yang dibutuhkan saat memilih subgraf untuk LLM di Pertemuan 13.
4. **Butuh pemeriksaan konsistensi.** Pelanggaran `owl:disjointWith` hanya terlihat bila reasoner menurunkan tipe lalu menemukan bentrok (Langkah 5). Jalur di query tidak pernah melaporkan kesalahan pemodelan.

| Kriteria | Jalur `wdt:P279*` di query | Reasoner + closure tersimpan |
|---|---|---|
| Kapan dihitung | Setiap kali query dijalankan | Sekali, sebelum query |
| Cocok untuk data | Milik orang lain, sangat besar (Wikidata) | Milik sendiri, ukuran terkendali (graf kampus) |
| Aturan yang tercakup | Hanya yang ditulis di query | Semua aturan profil (RDFS / OWL RL) |
| Kesegaran | Selalu mutakhir | Basi sampai dijalankan ulang |
| Pemeriksaan konsistensi | Tidak ada | Ada (pesan `ErrorMessage` di OWL RL) |

Bila memilih closure, syaratnya dua: closure disimpan **terpisah** dari asserted (`kampus_usu_inferred.ttl`), dan dibuat ulang oleh skrip setiap kali asserted berubah. Uji dosen baru di Langkah 3 menunjukkan alasannya: closure lama tetap menghitung 3 orang sampai program dijalankan ulang. Bila keduanya dicampur seperti v4, turunan basi tidak bisa lagi dipisahkan dan dibuang.

Jadi, untuk Wikidata saya menulis jalur di query, sedangkan untuk graf kampus saya menjalankan reasoner dan menyimpan closure terpisah. Bila suatu saat graf kampus menjadi sangat besar dan sering berubah, keduanya bisa digabung: taksonomi yang jarang berubah dimaterialisasi, sedangkan bagian yang cepat berubah ditelusuri dengan jalur saat query.

## Kesimpulan

Berdasarkan praktikum Inferensi dan Penalaran, dapat dipahami bahwa Reasoner membantu memperoleh pengetahuan baru dari fakta dan aturan yang telah didefinisikan dalam graf pengetahuan. RDFS dan OWL RL memiliki kemampuan inferensi yang berbeda sehingga pemilihan profil harus disesuaikan dengan kebutuhan dan struktur ontologi.

Pemisahan graf yang ditegaskan dan graf hasil inferensi juga penting untuk menjaga keterlacakan data. Selain itu, penggunaan domain, range, hierarki subclass, serta pemeriksaan konsistensi membantu memastikan bahwa hasil inferensi sesuai dengan maksud model pengetahuan yang dibuat.