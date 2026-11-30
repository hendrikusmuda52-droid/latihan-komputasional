#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Materi Persiapan Ujian Kelas 7 — Informatika
Format: Kisi-kisi + Ringkasan Materi GABUNG dalam 1 dokumen per bab.

4 materi:
1. Bab 1 — Informatika dan Penerapannya (kisi + ringkasan)
2. Bab 2 — Berpikir Komputasional (kisi + ringkasan)
3. Bab 3 — Sistem Komputer (kisi + ringkasan)
4. Bab 4 — Dampak Sosial Informatika, Keamanan Data & Literasi Digital (kisi + ringkasan)

Output: download/insert_materi_ujian_k7.sql
"""

import os

OUTPUT_PATH = "/home/z/my-project/download/insert_materi_ujian_k7.sql"
SUBJECT = "Informatika"
TARGET_KELAS = "7A,7B,7C"
TARGET_JENJANG = "SMP"


def sql_escape(text):
    """Escape single quote untuk PostgreSQL. JANGAN replace \\n — biarkan actual newline."""
    if text is None:
        return ""
    return text.replace("'", "''")


def sql_str(text):
    return f"'{sql_escape(text)}'"


# ════════════════════════════════════════════════════════════════════════
# BAB 1: INFORMATIKA DAN PENERAPANNYA
# ════════════════════════════════════════════════════════════════════════

MATERI_BAB1 = """# Bab 1: Informatika dan Penerapannya

Dokumen ini berisi kisi-kisi soal ujian dan ringkasan materi Bab 1. Gunakan kisi-kisi sebagai panduan fokus belajar, lalu pelajari ringkasan materinya.

## A. Kisi-Kisi Soal

| No | Materi Pokok | Submateri | Indikator Soal | Level |
|----|--------------|-----------|----------------|-------|
| 1 | Informatika & Keterampilan Generik | Konsep Dasar Informatika | Mengidentifikasi definisi inti dari ilmu Informatika terkait representasi data, algoritma, dan otomatisasi informasi | C1 |
| 2 | Informatika & Keterampilan Generik | Penerapan TIK | Menentukan bidang penerapan komputer pada kasus pemantauan suhu mesin pabrik menggunakan sensor secara real-time | C2 |
| 22 | Informatika & Keterampilan Generik | Penerapan TIK di Kesehatan | Menjelaskan tujuan pemanfaatan komputer dalam membantu tenaga medis menganalisis hasil pemindaian MRI secara akurat | C2 |

Level kognitif: C1 = ingat, C2 = paham, C3 = terapkan, C4 = analisis, C5 = evaluasi.

## B. Ringkasan Materi

### 1. Pengertian Informatika

Informatika adalah ilmu yang mempelajari tentang representasi data, algoritma, struktur data, dan proses otomatisasi informasi menggunakan teknologi komputer.

Tiga inti ilmu Informatika:
- **Representasi data**: bagaimana data (angka, teks, gambar, suara) disimpan dalam bentuk digital
- **Algoritma**: urutan langkah logis untuk memproses data
- **Otomatisasi informasi**: menggunakan komputer untuk memproses data secara otomatis

Contoh: Saat kita upload foto ke Instagram, terjadi: foto dikonversi jadi data digital (representasi), server Instagram memproses upload dengan algoritma tertentu, lalu foto muncul di feed teman secara otomatis.

### 2. Penerapan Komputer di Berbagai Bidang

#### Industri (Otomasi)

Penggunaan sensor komputer untuk memantau suhu atau mengendalikan mesin pabrik secara real-time.

Contoh:
- Sensor suhu di reaktor kimia memantau 24 jam, alarm bunyi jika suhu melebihi batas aman
- Robot perakitan mobil di pabrik Toyota bekerja presisi tanpa lelah
- Sensor kualitas air di PDAM mendeteksi kontaminan secara otomatis

Keuntungan otomasi industri:
- Bekerja 24 jam tanpa istirahat
- Presisi tinggi, minim human error
- Bisa operasi di lingkungan berbahaya (kimia, radiasi)

#### Kesehatan

Membantu tenaga medis menganalisis hasil pemeriksaan (seperti MRI atau rontgen) agar diagnosis lebih cepat dan akurat.

Contoh:
- **MRI (Magnetic Resonance Imaging)**: komputer memproses sinyal magnet dari tubuh jadi gambar 3D organ dalam. Dokter bisa lihat tumor tanpa operasi.
- **CT Scan**: gabungan rontgen + komputer menghasilkan gambar irisan tubuh
- **AI diagnosis**: algoritma AI bisa deteksi kanker payudara dari mammogram dengan akurasi 94%+

Mengapa komputer penting di kesehatan?
- Kecepatan: MRI scan diproses dalam detik, bukan jam
- Akurasi: AI tidak lelah, konsisten
- Visualisasi: gambar 3D organ sulit "dibayangkan" dokter tanpa bantuan komputer

### 3. Tips Belajar Bab 1

- Pahami 3 inti Informatika (representasi data, algoritma, otomatisasi)
- Hafalkan contoh penerapan di industri (sensor, robot) dan kesehatan (MRI, CT scan)
- Untuk soal C2/C3, pikirkan kasus nyata dan hubungkan ke konsep
"""


# ════════════════════════════════════════════════════════════════════════
# BAB 2: BERPIKIR KOMPUTASIONAL
# ════════════════════════════════════════════════════════════════════════

MATERI_BAB2 = """# Bab 2: Berpikir Komputasional (Computational Thinking)

Dokumen ini berisi kisi-kisi soal ujian dan ringkasan materi Bab 2.

## A. Kisi-Kisi Soal

| No | Materi Pokok | Submateri | Indikator Soal | Level |
|----|--------------|-----------|----------------|-------|
| 11 | Berpikir Komputasional | Dekomposisi | Menerapkan langkah dekomposisi dalam memecah pembuatan laporan dampak polusi plastik menjadi sub-bab terstruktur | C3 |
| 12 | Berpikir Komputasional | Pengenalan Pola (Pattern Recognition) | Mengidentifikasi penerapan pengenalan pola pada kesamaan logika fitur belanja di berbagai aplikasi toko | C2 |
| 13 | Berpikir Komputasional | Abstraksi | Menjelaskan konsep abstraksi pada penyembunyian kerumitan teknis di balik pengiriman pesan di aplikasi | C2 |
| 14 | Berpikir Komputasional | Algoritma Percabangan | Mengidentifikasi contoh algoritma sederhana yang memuat satu kondisi keputusan (Jika... Maka... Jika tidak...) | C2 |
| 15 | Berpikir Komputasional | Ciri-Ciri Algoritma | Membedakan karakteristik algoritma yang baik dengan sifat yang tidak tepat (hasil akhir ambigu) | C2 |
| 25 | Berpikir Komputasional | Manfaat Berpikir Komputasional | Membedakan manfaat utama berpikir komputasional dari aktivitas menghafal spesifikasi perangkat keras | C2 |
| 27 | Berpikir Komputasional | Representasi Algoritma | Mengidentifikasi bentuk penyajian urutan langkah menyalakan lampu sebagai algoritma deskriptif | C1 |
| 33 | Berpikir Komputasional | Evaluasi Solusi | Mengidentifikasi tahap pengujian efisiensi dan kesesuaian program sebagai bagian dari proses evaluasi | C2 |
| 36 | Uraian | Berpikir Komputasional & Keamanan Akun | Menyusun algoritma deskriptif secara runtut dan logis untuk proses mengganti kata sandi akun daring dengan memperhatikan aspek keamanan dasar | C3 |
| 37 | Uraian | Berpikir Komputasional | Menerapkan dan memberikan contoh konkret pilar Dekomposisi dan Pengenalan Pola dalam merencanakan kegiatan "Festival Band" sekolah | C4 |
| 39 | Uraian | Berpikir Komputasional | Merancang algoritma deskriptif untuk sistem antrian pemesanan makanan di kantin sekolah mulai dari pengambilan nomor hingga penerimaan pesanan | C3 |

Level kognitif: C1 = ingat, C2 = paham, C3 = terapkan, C4 = analisis, C5 = evaluasi.

## B. Ringkasan Materi

### 1. Apa itu Berpikir Komputasional?

Berpikir komputasional adalah metode pemecahan masalah secara logis dan sistematis. Penting: ini BUKAN menghafal spesifikasi perangkat keras, melainkan cara berpikir untuk pecah masalah.

### 2. Empat Pilar Utama + Tahap Evaluasi

#### Pillar 1: Dekomposisi (Decomposition)

Memecah masalah besar dan kompleks menjadi bagian-bagian kecil yang lebih mudah dikelola.

Contoh:
- Membuat laporan "Dampak Polusi Plastik" → pecah jadi sub-bab: Definisi, Sumber, Dampak, Solusi
- Festival Band sekolah → pecah jadi divisi: acara, perlengkapan, konsumsi, publikasi
- Memasak nasi goreng → pecah jadi: siapkan bahan, masak nasi, tumis bumbu, sajikan

Manfaat dekomposisi: masalah jadi lebih ringan, bisa dibagi tim, mudah dikerjakan.

#### Pillar 2: Pengenalan Pola (Pattern Recognition)

Menemukan kesamaan ciri, urutan, atau logika di antara berbagai masalah.

Contoh:
- Alur keranjang belanja + checkout di Tokopedia, Shopee, Lazada = SAMA (tambah ke keranjang → isi alamat → pilih pembayaran → konfirmasi). Cukup paham 1, bisa pakai semua.
- Pola lampu lalu lintas: merah (berhenti) → kuning (siap) → hijau (jalan) → berulang
- Pola deret 2, 4, 6, 8 → pola "bilangan genap" → next: 10, 12, 14

Manfaat: kalau sudah pernah solve masalah serupa, solusi bisa di-reuse.

#### Pillar 3: Abstraksi (Abstraction)

Menyaring informasi yang penting saja dan mengabaikan detail rumit yang tidak perlu diketahui pengguna.

Contoh:
- WhatsApp: user cukup ketik pesan + tekan "Kirim". Tidak perlu tahu proses enkripsi, routing via server, sinyal 4G/5G ke menara pemancar, dst.
- Mobil: driver cuma pedal gas + setir. Tidak perlu tahu pembakaran di ruang mesin, transmisi, differential.
- Maps: user cari lokasi + lihat rute. Tidak perlu tahu algoritma dijkstra/A* di baliknya.

Manfaat: user fokus pada tujuan, tidak dibebani kompleksitas teknis.

#### Pillar 4: Algoritma (Algorithm)

Menyusun urutan langkah-langkah penyelesaian masalah secara jelas, logis, terbatas (dapat diakhiri), dan tidak ambigu.

**Ciri algoritma yang baik:**
- **Jelas dan tidak ambigu**: setiap langkah punya satu interpretasi
- **Terbatas**: punya awal dan akhir (tidak infinite loop)
- **Hasil akhir pasti**: tidak boleh ambigu
- **Urutan logis**: langkah 1 → 2 → 3 (tidak boleh loncat acak)

Contoh algoritma buruk: "Masak nasi, lalu makan." → Ambigu! Tidak ada langkah mencuci beras, masukkan air, nunggu matang.

Contoh algoritma baik:

```
1. Cuci beras 3 kali
2. Masukkan beras ke rice cooker
3. Tambahkan air hingga 1 ruas jari
4. Tutup rice cooker, tekan tombol "Cook"
5. Tunggu sampai tombol pindah ke "Warm"
6. Nasi siap disajikan
```

### 3. Jenis Algoritma Berdasarkan Penyajian

#### Algoritma Deskriptif

Algoritma yang ditulis menggunakan kalimat bahasa sehari-hari dalam bentuk poin atau nomor urut.

Contoh — algoritma menyalakan lampu:

```
1. Ambil remote AC
2. Arahkan remote ke AC
3. Tekan tombol ON
4. Tunggu 3 detik
5. Lampu AC menyala
```

#### Algoritma Percabangan (Keputusan)

Menggunakan syarat kondisi (Jika [kondisi] maka [aksi 1], jika tidak maka [aksi 2]).

Contoh — algoritma keputusan berangkat sekolah:

```
1. Cek cuaca di luar
2. JIKA hujan MAKA:
   a. Ambil payung
   b. Pakai jas hujan
3. JIKA TIDAK hujan MAKA:
   a. Berangkat biasa
4. Berangkat ke sekolah
```

### 4. Tahap Evaluasi

Setelah algoritma disusun, tahap evaluasi = menguji apakah algoritma atau program sudah berjalan sesuai rencana dan efisien.

Yang dicek di evaluasi:
- **Kesesuaian**: apakah output sesuai harapan?
- **Efisiensi**: apakah langkah bisa dipersingkat? Ada langkah berlebihan?
- **Edge case**: bagaimana kalau input tidak biasa? Apakah tetap jalan?

Contoh: Algoritma "ambil nomor antrian → tunggu → pesan makanan → bayar → terima makanan". Evaluasi: bagaimana kalau antrian penuh? Bagaimana kalau pesanan habis? Perlu tambah kondisi untuk handle kasus ini.

### 5. Contoh Soal Uraian + Jawaban

#### Soal 36: Algoritma Ganti Kata Sandi Akun Daring

Susun algoritma deskriptif untuk mengganti kata sandi dengan memperhatikan keamanan dasar.

**Jawaban:**

```
1. Login ke akun dengan kata sandi lama
2. Buka menu Pengaturan > Keamanan > Ganti Kata Sandi
3. Buat kata sandi baru yang kuat:
   a. Minimal 8-12 karakter
   b. Kombinasi huruf besar, huruf kecil, angka, simbol
   c. Hindari nama sendiri / tanggal lahir
4. Ketik kata sandi baru di kolom "Password Baru"
5. Ketik ulang di kolom "Konfirmasi Password"
6. Klik tombol "Simpan" / "Update"
7. Logout, lalu login ulang dengan kata sandi baru untuk verifikasi
8. JIKA berhasil login MAKA: catat kata sandi baru di password manager
9. JIKA gagal login MAKA: ulangi proses dari langkah 1
```

#### Soal 37: Festival Band — Dekomposisi & Pengenalan Pola

Terapkan pilar Dekomposisi dan Pengenalan Pola dalam merencanakan "Festival Band" sekolah.

**Jawaban:**

**Dekomposisi** — pecah Festival Band jadi:

- Divisi Acara: susun jadwal penampilan band, MC, rundown
- Divisi Perlengkapan: sound system, panggung, kursi penonton
- Divisi Konsumsi: makanan panitia, snack, minuman
- Divisi Publikasi: poster, sosmed, undangan
- Divisi Keamanan: tiket, gate, satpam, P3K

**Pengenalan Pola** — cari pola dari acara sekolah sebelumnya:

- Pola "open gate → open gate panitia → start show" → sama dengan acara ospek tahun lalu
- Pola rundown "sambutan → laporan → hiburan → penutup" → mirip upacara bendera
- Pola distribusi tugas → mirip panitia classmeeting

Manfaat: tidak perlu mulai dari nol, tinggal adaptasi template yang sudah ada.

### 6. Tips Belajar Bab 2

- Pahami 4 pilar dengan contoh masing-masing
- Bedakan algoritma deskriptif (poin/nomor) vs percabangan (jika-maka)
- Hafalkan ciri algoritma baik: jelas, terbatas, hasil pasti, urut logis
- Latihan susun algoritma untuk aktivitas sehari-hari (memasak, berangkat sekolah, dll)
"""


# ════════════════════════════════════════════════════════════════════════
# BAB 3: SISTEM KOMPUTER
# ════════════════════════════════════════════════════════════════════════

MATERI_BAB3 = """# Bab 3: Sistem Komputer

Dokumen ini berisi kisi-kisi soal ujian dan ringkasan materi Bab 3.

## A. Kisi-Kisi Soal

| No | Materi Pokok | Submateri | Indikator Soal | Level |
|----|--------------|-----------|----------------|-------|
| 3 | Sistem Komputer | Sejarah & Perkembangan Komputer | Mengidentifikasi istilah penyusutan ukuran fisik komputer dari tabung hampa hingga Integrated Circuit (IC) | C1 |
| 4 | Sistem Komputer | Perangkat Keras (Input) | Menentukan perangkat keras masukan (scanner) yang tepat untuk memindai sketsa gambar kertas menjadi file digital | C2 |
| 5 | Sistem Komputer | Perangkat Keras (Output) | Menjelaskan fungsi kartu grafis (VGA Card) sebagai perangkat keluaran khusus grafis dalam menampilkan visual | C2 |
| 6 | Sistem Komputer | Media Penyimpanan | Merekomendasikan jenis penyimpanan berkecepatan tinggi (SSD) untuk membuka file video mentah berukuran besar tanpa jeda (lag) | C3 |
| 7 | Sistem Komputer | Memori Utama & Penyimpanan | Membedakan sifat penyimpanan sementara (volatil) pada RAM dan penyimpanan permanen (non-volatil) pada Hard Disk | C2 |
| 8 | Sistem Komputer | Interaksi Perangkat | Menjelaskan hubungan hierarkis antara perangkat keras, sistem operasi, dan perangkat lunak aplikasi | C2 |
| 9 | Perangkat Lunak Aplikasi | Aplikasi Perkantoran | Menentukan perangkat lunak pengolah angka (Microsoft Excel / Google Sheets) untuk membuat jadwal, tabel, dan grafik kemajuan proyek | C3 |
| 10 | Perangkat Lunak | Lisensi Perangkat Lunak | Mengidentifikasi jenis lisensi perangkat lunak gratis dengan fitur berbayar (Shareware) | C1 |
| 21 | Sistem Komputer | Analisis Kinerja Perangkat | Mendiagnosis komponen perangkat keras (RAM) yang perlu ditingkatkan untuk mengatasi komputer lambat saat multitasking | C4 |
| 23 | Jaringan Komputer & Internet | Perangkat Jaringan Nirkabel | Mengidentifikasi perangkat keras (Wi-Fi Adapter / Wireless Card) yang dibutuhkan agar komputer terhubung ke jaringan Wi-Fi | C1 |
| 24 | Jaringan Komputer & Internet | Peramban Web (Web Browser) | Menjelaskan fungsi utama aplikasi peramban web dalam mengakses dan menavigasi informasi di internet | C1 |
| 28 | Perangkat Lunak | Lisensi Open Source | Menjelaskan hak kebebasan pengguna dalam menggunakan, memodifikasi, dan mendistribusikan ulang perangkat lunak Open Source | C2 |
| 30 | Sistem Komputer | Sistem Operasi | Mengidentifikasi peran Sistem Operasi dalam menyediakan antarmuka grafis (GUI) untuk memudahkan interaksi pengguna | C1 |
| 31 | Sistem Komputer | Perangkat Keras (Output) | Mengidentifikasi perangkat keluaran (Printer) yang mengubah data digital menjadi cetakan fisik di kertas | C1 |
| 32 | Perangkat Lunak Aplikasi | Aplikasi Desain Grafis | Menentukan perangkat lunak grafis berbasis vektor (Adobe Illustrator / CorelDRAW) untuk membuat logo agar tidak pecah saat diperbesar | C3 |
| 35 | Sistem Komputer | Ekstensi File & Aplikasi | Mendiagnosis penyebab file berekstensi .PDF gagal dibuka karena ketiadaan aplikasi pembaca yang sesuai (PDF reader) | C3 |
| 38 | Uraian | Sistem Komputer | Menganalisis penyebab kelambatan laptop berspesifikasi rendah (Dual-core, RAM 2GB, HDD 500GB) untuk pembelajaran daring serta menentukan prioritas perbaikannya | C4 |

Level kognitif: C1 = ingat, C2 = paham, C3 = terapkan, C4 = analisis.

## B. Ringkasan Materi

### 1. Perkembangan Komputer (Miniaturisasi)

Evolusi ukuran fisik komputer dari sangat besar ke sangat kecil:

**Generasi 1 — Tabung Hampa (1940-1959)**

- Ukuran: sebesar ruangan (ENIAC = 167 m²)
- Komponen: tabung hampa vacuum tube
- Contoh: ENIAC, UNIVAC I

**Generasi 2 — Transistor (1959-1965)**

- Ukuran: sebesar lemari
- Komponen: transistor (lebih kecil dari tabung hampa)
- Lebih cepat, lebih hemat listrik

**Generasi 3 — Integrated Circuit / IC (1965-1971)**

- Ukuran: sebesar meja
- Komponen: ribuan transistor dalam 1 chip IC
- Istilah kunci: **miniaturisasi** = penyusutan ukuran fisik

**Generasi 4 — Microprocessor (1971-sekarang)**

- Ukuran: desktop, laptop, smartphone
- Komponen: jutaan-miliaran transistor dalam 1 chip microprocessor
- Contoh: Intel Core, AMD Ryzen, Apple M-series

### 2. Perangkat Keras (Hardware)

#### Perangkat Input (Masukan)

- **Scanner**: memindai dokumen/gambar fisik menjadi digital. Contoh: scan sketsa gambar kertas → jadi file JPG.
- **Mouse**: pointer untuk navigasi
- **Keyboard**: input teks
- **Webcam**: input video
- **Mikrofon**: input suara

#### Perangkat Proses & Grafis

- **Processor (CPU)**: otak komputer, memproses semua instruksi
- **VGA Card (Video Graphics Array Card)**: mengolah dan menampilkan keluaran khusus grafis/visual yang detail. Penting untuk gaming, video editing, desain 3D.

#### Perangkat Output (Keluaran)

- **Printer**: mencetak data digital ke kertas (mengubah digital → fisik)
- **Monitor**: menampilkan visual
- **Proyektor**: menampilkan visual ke layar besar
- **Speaker**: output suara

#### Perangkat Jaringan

- **Wi-Fi Adapter / Wireless Card**: menghubungkan komputer ke jaringan nirkabel Wi-Fi. Desktop tanpa Wi-Fi bawaan butuh adapter ini.

### 3. Memori dan Media Penyimpanan

#### RAM (Random Access Memory)

- Bersifat **volatil** (temporer): data hilang saat listrik padam / komputer mati
- Fungsi: memori sementara saat program berjalan
- Kapasitas kecil (2GB) → komputer lambat saat **multitasking** (buka banyak aplikasi)
- Kapasitas standar sekarang: 8GB-16GB

Contoh: Saat buka Chrome + Word + Zoom + Spotify bersamaan, RAM kecil = laptop lag karena tidak muat.

#### Hard Disk (HDD)

- Bersifat **non-volatil** (permanen): data tetap tersimpan meski komputer mati
- Kapasitas besar (500GB-2TB)
- Kecepatan: 5400-7200 RPM (relatif lambat)

#### SSD (Solid State Drive)

- Bersifat non-volatil (permanen)
- **Jauh lebih cepat** dari HDD (10-50x lebih cepat)
- Tidak ada moving parts (lebih tahan guncangan)
- Cocok untuk: edit video berat, akselerasi laptop lama, OS drive

| Aspek | HDD | SSD |
|-------|-----|-----|
| Kecepatan | 100-200 MB/s | 500-7000 MB/s |
| Harga | Murah | Mahal |
| Daya tahan | Rentan guncangan | Tahan guncangan |
| Cocok untuk | Storage massal | OS, aplikasi berat |

Rekomendasi: Untuk buka file video mentah berukuran besar tanpa lag → gunakan **SSD**.

### 4. Hubungan Komponen Komputer

Hierarki: **Perangkat Keras** → **Sistem Operasi** → **Perangkat Lunak Aplikasi**

```
[Perangkat Keras: CPU, RAM, HDD]
        ↓ menjalankan
[Sistem Operasi: Windows, macOS, Linux]
        ↓ menyediakan GUI (icon, menu, window)
[Perangkat Lunak Aplikasi: Word, Chrome, Excel]
```

Penjelasan:
1. **Perangkat Keras** = mesin fisik. Tidak bisa apa-apa tanpa OS.
2. **Sistem Operasi (OS)** = software yang mengelola hardware + menyediakan **GUI (Graphical User Interface)** berisi ikon dan menu. Tanpa OS, user harus ketik command di terminal.
3. **Perangkat Lunak Aplikasi** = program untuk tugas spesifik. Butuh OS untuk jalan.

### 5. Perangkat Lunak Aplikasi & Ekstensi File

#### Pengolah Angka (Spreadsheet)

- **Microsoft Excel / Google Sheets**: membuat jadwal, tabel, perhitungan, grafik
- Cocok untuk: jadwal pelajaran, laporan keuangan, tracking kemajuan proyek
- Fitur: formula (SUM, AVERAGE, IF), chart, pivot table

#### Desain Grafis Vektor

- **Adobe Illustrator / CorelDRAW**: membuat logo atau ilustrasi yang **tidak pecah** saat diperbesar
- Berbasis vector (math-based), bukan pixel
- Cocok untuk: logo perusahaan, ilustrasi, icon, tipografi

Catatan: Photoshop = raster (pixel-based, pecah jika diperbesar). Illustrator = vector (tidak pecah).

#### Peramban Web (Web Browser)

- Aplikasi untuk mengakses dan menjelajahi halaman internet
- Contoh: Mozilla Firefox, Google Chrome, Microsoft Edge, Safari
- Fungsi utama: render HTML/CSS/JS dari website jadi halaman visual

#### Kesesuaian Ekstensi File & Aplikasi

Setiap ekstensi file butuh aplikasi pembuka yang sesuai:

| Ekstensi | Aplikasi Pembuka |
|----------|------------------|
| .pdf | PDF Reader (Adobe Acrobat, Foxit) |
| .docx | Microsoft Word |
| .xlsx | Microsoft Excel |
| .pptx | Microsoft PowerPoint |
| .mp4 | Video Player (VLC, Media Player) |
| .jpg/.png | Image Viewer / Photoshop |
| .ai | Adobe Illustrator |
| .blend | Blender |

Jika file `.PDF` gagal dibuka → kemungkinan tidak ada aplikasi **PDF Reader** di komputer. Solusi: install Adobe Acrobat Reader / Foxit Reader.

### 6. Jenis Lisensi Perangkat Lunak

| Jenis | Biaya | Source Code | Contoh |
|-------|-------|-------------|--------|
| **Freeware** | Gratis | Tertutup | Chrome, VLC, Adobe Reader |
| **Shareware** | Gratis trial, bayar untuk fitur penuh | Tertutup | WinRAR (trial 40 hari), Adobe Photoshop (trial 7 hari) |
| **Open Source** | Gratis | Terbuka (bisa lihat, modifikasi, distribusi ulang) | Linux, Firefox, LibreOffice, GIMP |
| **Proprietary** | Berbayar | Tertutup | Microsoft Office, Adobe CC |

Penjelasan:
- **Freeware**: gratis sepenuhnya, tapi tidak bisa modifikasi
- **Shareware**: gratis unduh + coba, fitur lengkap/canggih terkunci, harus bayar untuk buka
- **Open Source**: bebas digunakan, dipelajari, dimodifikasi, dan didistribusikan ulang source code-nya

### 7. Contoh Soal Uraian + Jawaban

#### Soal 38: Laptop Spesifikasi Rendah untuk Pembelajaran Daring

Laptop Dual-core, RAM 2GB, HDD 500GB. Kelambatan saat pembelajaran daring (Zoom + Chrome + Word). Analisis penyebab + prioritas perbaikan.

**Jawaban:**

**Analisis penyebab:**

- **RAM 2GB terlalu kecil**: Zoom (1GB) + Chrome (1GB) + Word (0.5GB) = 2.5GB > 2GB RAM. Sistem pakai swap ke HDD, sangat lambat.
- **HDD 500GB lambat**: Hard disk mekanis punya RPM 5400-7200, baca-tulis lambat. Boot Windows + buka Zoom = lama.
- **Dual-core processor minim**: 2 core kesulitan multitasking berat (Zoom video processing + Chrome + Word).

**Prioritas perbaikan (urutan efisiensi biaya vs dampak):**

1. **Tingkatkan RAM ke 8GB** (prioritas #1) — paling murah (~Rp 300rb-500rb), dampak paling besar. Multitasking jadi lancar.
2. **Ganti HDD → SSD 240GB** (prioritas #2) — biaya Rp 300rb-500rb. Boot Windows dari 2 menit → 20 detik. Buka aplikasi 10x lebih cepat.
3. **Processor**: TIDAK direkomendasikan upgrade (biaya tidak efisien, lebih baik beli laptop baru).
4. **Alternatif**: Tambah RAM 4GB (total 6GB) untuk hemat biaya, atau upgrade ke 8GB langsung.

**Rekomendasi akhir**: RAM 8GB + SSD 240GB. Total biaya ~Rp 700rb-1jt. Performa meningkat 5-10x untuk pembelajaran daring.

### 8. Tips Belajar Bab 3

- Hafalkan urutan perkembangan komputer (Tabung Hampa → Transistor → IC → Microprocessor)
- Bedakan Input / Output / Proses / Storage dengan contoh masing-masing
- Paham beda RAM (volatil) vs HDD/SSD (non-volatil)
- Hafalkan tabel perbandingan HDD vs SSD
- Paham hierarki: Hardware → OS → Aplikasi
- Hafalkan jenis lisensi perangkat lunak (Freeware vs Shareware vs Open Source vs Proprietary)
"""


# ════════════════════════════════════════════════════════════════════════
# BAB 4: DAMPAK SOSIAL INFORMATIKA, KEAMANAN DATA & LITERASI DIGITAL
# ════════════════════════════════════════════════════════════════════════

MATERI_BAB4 = """# Bab 4: Dampak Sosial Informatika, Keamanan Data & Literasi Digital

Dokumen ini berisi kisi-kisi soal ujian dan ringkasan materi Bab 4.

## A. Kisi-Kisi Soal

| No | Materi Pokok | Submateri | Indikator Soal | Level |
|----|--------------|-----------|----------------|-------|
| 16 | Dampak Sosial Informatika | Etiket Digital (Netiquette) | Menentukan respons yang sopan dan konstruktif sesuai etiket digital saat berdiskusi di grup belajar daring | C3 |
| 17 | Dampak Sosial Informatika | Jejak Digital (Digital Footprint) | Menganalisis alasan mengapa data yang dihapus di media sosial belum tentu hilang sepenuhnya dari internet | C3 |
| 18 | Dampak Sosial Informatika | Hak Cipta & Plagiasi | Mengevaluasi tindakan penggunaan gambar dari internet untuk tugas presentasi sekolah tanpa mencantumkan sumber | C3 |
| 19 | Keamanan Data & Digital | Manajemen Kata Sandi | Menjelaskan risiko keamanan penggunaan satu kata sandi yang sama untuk berbagai akun digital | C2 |
| 20 | Keamanan Data & Digital | Penipuan Daring (Phishing) | Menentukan langkah aman saat menerima surel (email) mencurigakan berisi tautan klaim hadiah palsu | C3 |
| 26 | Dampak Sosial Informatika | Keamanan & Etika Media Sosial | Mengidentifikasi bentuk perundungan dunia maya (cyberbullying) melalui penyebaran konten memalukan tanpa izin | C1 |
| 29 | Dampak Sosial Informatika | Privasi Data Pribadi | Menjelaskan pentingnya membaca Kebijakan Privasi (Privacy Policy) sebelum mendaftar akun pada suatu layanan digital | C2 |
| 34 | Dampak Sosial Informatika | Literasi Informasi | Mengidentifikasi istilah verifikasi fakta (fact-checking) untuk memeriksa kebenaran berita sebelum menyebarkannya | C1 |
| 40 | Uraian | Dampak Sosial Informatika | Mengevaluasi dampak psikologis positif dan negatif penggunaan filter media sosial pada remaja serta merumuskan sikap kritis bermedia sosial | C5 |

Level kognitif: C1 = ingat, C2 = paham, C3 = terapkan, C4 = analisis, C5 = evaluasi.

## B. Ringkasan Materi

### 1. Keamanan Akun dan Ancaman Siber

#### Kata Sandi (Password) yang Kuat

Karakteristik kata sandi kuat:

- Minimal 8-12 karakter
- Kombinasi huruf besar (A-Z), huruf kecil (a-z), angka (0-9), simbol (!@#$%^&)
- Hindari: nama sendiri, tanggal lahir, nama hewan peliharaan
- Hindari: kata umum ("password", "123456", "qwerty")

Contoh kata sandi LEMAH: `andi2008` (nama + tahun lahir, mudah ditebak)
Contoh kata sandi KUAT: `K!s4#mEmB1r4` (campuran huruf besar-kecil, angka, simbol, panjang 12)

#### Manajemen Kata Sandi — Jangan Pakai 1 Password untuk Semua Akun

Risiko pakai 1 kata sandi sama untuk semua akun:

- Jika 1 akun bocor (misal: database Tokopedia hack) → peretas coba kata sandi yang sama di Gmail, Instagram, Mobile Banking
- Berbahaya jika kata sandi yang bocor adalah kata sandi email utama (bisa reset semua akun lain)

Solusi:
- Gunakan kata sandi BERBEDA untuk setiap akun
- Pakai **Password Manager** (Bitwarden, 1Password) untuk menyimpan semua kata sandi terenkripsi
- Cukup hafal 1 master password untuk buka password manager

#### Phishing / Scam (Penipuan Daring)

Penipuan melalui email, pesan, atau tautan palsu untuk mencuri data pribadi.

Ciri email phishing:
- Alamat pengirim mirip tapi tidak persis (`bank-mandiri@gmail.com` bukan `@bankmandiri.co.id`)
- Tautan menuju situs palsu (cek URL sebelum klik)
- Bahasa mendesak: "Akun diblokir dalam 24 jam!"
- Iming-iming hadiah: "Selamat! Anda menang iPhone 15. Klik link untuk klaim."
- Minta data sensitif via email (bank asli tidak pernah minta PIN via email)

**Langkah aman saat terima email mencurigakan:**

1. **Jangan klik tautan** atau buka lampiran
2. **Jangan isi data pribadi** apapun
3. **Verifikasi via channel resmi** (telepon bank langsung, cek website resmi)
4. **Hapus email** tersebut
5. **Laporkan** ke tim IT sekolah / pihak berwajib
6. **Block sender** supaya tidak kirim lagi

### 2. Privasi dan Jejak Digital

#### Kebijakan Privasi (Privacy Policy)

Dokumen yang wajib dibaca sebelum mendaftar akun untuk mengetahui:
- Data apa yang dikumpulkan (nama, email, lokasi, riwayat browsing)
- Bagaimana data digunakan (personalisasi iklan, analitik, dibagi ke pihak ketiga)
- Bagaimana data dilindungi (enkripsi, siapa bisa akses)
- Hak user (akses, hapus, modifikasi data)

Mengapa penting baca Privacy Policy?
- Beberapa aplikasi jual data user ke advertiser
- Beberapa aplikasi akses kamera/mikrofon tanpa sadar
- Tanpa baca, kita tidak tahu data kita dipakai untuk apa

#### Jejak Digital (Digital Footprint)

Segala aktivitas kita di internet (posting, like, comment, search, check-in).

**Fakta penting:** Menghapus unggahan di media sosial **tidak menjamin** jejak digital hilang bersih karena:

- **Server arsip**: web.archive.org simpan snapshot website sejak 1996. Postingan yang sudah dihapus mungkin masih ada di arsip.
- **Cache mesin pencari**: Google simpan cache halaman web. Walaupun aslinya dihapus, cache bisa masih ada berhari-hari.
- **Screenshot orang lain**: siapa saja bisa screenshot postingan kita. Sekali di-share, kita tidak kontrol lagi.
- **Backup server**: provider email/sosmed punya backup harian/mingguan. Data "terhapus" bisa masih ada di backup.

Pelajaran: Sebelum posting, pikirkan "Apakah ini pantas dilihat selamanya?" Karena di internet, "delete" tidak selalu berarti hilang.

### 3. Etika Digital, Hak Cipta, dan Literasi Informasi

#### Etiket Digital (Netiquette)

Bersikap sopan, menghargai sesama, dan membantu dengan baik saat berdiskusi di forum daring.

Aturan netiquette di grup belajar daring:

- **Sopan**: gunakan bahasa baku, hindari caps lock ( = berteriak)
- **Konstruktif**: kalau kritik, sertakan saran perbaikan. Bukan hanya "salah".
- **Hormati privasi**: jangan share screenshot chat tanpa izin
- **Fokus topik**: jangan OOT (out of topic) di grup belajar
- **Tidak spam**: jangan banjiri grup dengan forward berita hoax / meme
- **Maaf jika salah**: kalau salah info, segera koreksi + minta maaf

Contoh respons TIDAK SOPAN: "Jawabanmu salah banget sih, ga pinter-pinter."
Contoh respons SOPAN & KONSTRUKTIF: "Menurut saya jawabanmu kurang tepat di bagian X. Sebaiknya pakai rumus Y karena..."

#### Cyberbullying

Tindakan menyebarkan foto/video memalukan teman **tanpa izin** untuk mengejek di media sosial.

Bentuk cyberbullying:
- Spread foto jelek teman tanpa izin
- Bikin grup khusus untuk hujat seseorang
- Comment cacian di postingan
- Spread rahasia teman
- Exclude seseorang dari grup chat sengaja

Dampak korban: depresi, anxiety, bahkan bunuh diri. Jangan pernah jadi pelaku, dan kalau jadi korban → laporkan ke ortu/guru, jangan hadapi sendirian.

#### Hak Cipta & Plagiasi

Mengambil gambar dari internet (termasuk untuk tugas sekolah) tetap **wajib mencantumkan sumber aslinya** agar menghargai karya pencipta.

Yang termasuk pelanggaran hak cipta:
- Pakai gambar Google tanpa credit → PLAGIAT
- Copy-paste artikel tanpa kutip → PLAGIAT
- Remix video YouTube tanpa izin → bisa kena strike
- Pakai musik berbayar di video tanpa lisensi → kena copyright claim

Cara menghargai hak cipta:
- Cantumkan sumber: "Sumber: [URL]" atau "Foto oleh: [Nama]"
- Pakai gambar berlisensi Creative Commons / Public Domain (Unsplash, Pexels, Pixabay)
- Buat karya original kalau bisa
- Minta izin tertulis untuk komersial

#### Verifikasi Fakta (Fact-Checking)

Kebiasaan mengecek kebenaran informasi sebelum mempercayai dan menyebarkannya agar terhindar dari hoaks.

Cara fact-checking:
1. **Cek sumber**: siapa yang publikasi? Situs resmi / blog anonim?
2. **Cek tanggal**: berita lama sering viral lagi sebagai "berita baru"
3. **Cross-check**: bandingkan dengan media kredibel lain (Kompas, Tempo, Detik)
4. **Cek penulis**: apakah ahli di bidang itu?
5. **Cek referensi**: ada link sumber asli?
6. **Pakai工具 fact-check**: cekfakta.com, turnbackhoax.id, snopes.com

Ciri berita hoaks:
- Judul clickbait (sensasional, ALL CAPS)
- Tidak ada nama penulis
- Tidak ada tanggal publikasi
- Sumber tidak jelas / forum anonim
- Minta disebar ke 10 grup lain

#### Sikap Kritis Bermedia Sosial

Menyadari bahwa tampilan di media sosial (seperti penggunaan filter/efek wajah) sering kali **tidak mencerminkan realitas asli** sehingga tidak perlu membandingkan diri secara berlebihan.

Mengapa filter berbahaya secara psikologis?
- **Dampak positif**: kreativitas, ekspresi diri, hiburan
- **Dampak negatif**:
  - Body image disorder: bandingkan diri dengan "wajah filtered" orang lain
  - Self-esteem turun: merasa tidak cantik/tampan tanpa filter
  - FOMO (Fear Of Missing Out): lihat postingan orang lain, merasa hidup sendiri membosankan
  - Dysmorphia: tidak nyaman dengan wajah asli sendiri

**Sikap kritis**:
- Sadari filter adalah "realitas yang diedit", bukan realitas
- Batasi waktu scrolling sosmed (max 1-2 jam/hari)
- Follow akun yang inspiratif, unfollow yang bikin insecure
- Bandingkan diri dengan diri sendiri di masa lalu, bukan dengan orang lain
- Bicarakan ke ortu/konselor kalau merasa insecure berlebihan

### 4. Contoh Soal Uraian + Jawaban

#### Soal 40: Dampak Filter Media Sosial pada Remaja

Evaluasi dampak psikologis positif dan negatif penggunaan filter media sosial pada remaja, serta rumuskan sikap kritis bermedia sosial.

**Jawaban:**

**Dampak positif:**
1. **Kreativitas**: filter memungkinkan eksplorasi berbagai look/gaya, melatih estetika
2. **Ekspresi diri**: filter bisa jadi alat self-expression (anime look, vintage look, dll)
3. **Hiburan**: filter lucu bisa hibur diri dan teman, perkuat relasi
4. **Kepercayaan diri**: bagi yang punya insecurities minor, filter bisa bantu "trial run" sebelum tampil natural

**Dampak negatif:**
1. **Body dysmorphia**: remaja bandingkan wajah asli dengan wajah filtered, merasa tidak cukup cantik/tampan
2. **Self-esteem turun**: lihat postingan filtered teman, merasa inferior
3. **Distorsi realitas**: lupa bahwa wajah di sosmed adalah hasil edit, bukan realitas
4. **Addictive**: filter bisa bikin dependen, tidak berani tampil natural
5. **FOMO**: melihat "kesempurnaan" orang lain, merasa hidup sendiri kurang

**Sikap kritis bermedia sosial:**

1. **Awareness**: sadari bahwa 90% foto sosmed sudah di-filter/edit. Jangan jadikan standar realistis
2. **Digital detox**: batasi waktu scrolling, atur waktu tanpa sosmed (misal: tidak buka sebelum tidur)
3. **Curated feed**: follow akun body-positive, mental health, edukasi. Unfollow yang bikin insecure
4. **Self-compassion**: bandingkan diri dengan diri sendiri di masa lalu, bukan dengan orang lain
5. **Real interaction**: luangkan waktu untuk interaksi tatap muka, bukan hanya virtual
6. **Seek help**: kalau rasa insecure berlebihan, bicarakan dengan ortu, guru BK, atau psikolog

**Kesimpulan**: Filter media sosial netral — bukan baik atau buruk secara mutlak. Tergantung cara pakai. Remaja perlu literasi digital + kesadaran diri agar tidak terjebak perbandingan tidak sehat.

### 5. Tips Belajar Bab 4

- Hafalkan ciri email phishing + langkah aman (jangan klik, verifikasi, hapus, lapor)
- Paham kenapa "delete" di sosmed tidak hilangkan jejak 100%
- Bedakan freeware / shareware / open source (kuncinya: source code terbuka/tertutup)
- Hafalkan ciri cyberbullying + dampak korban
- Paham cara fact-checking (cek sumber, tanggal, cross-check, dll)
- Untuk soal C5 (evaluasi), gunakan struktur: dampak positif + dampak negatif + sikap kritis + contoh konkret
"""


# ════════════════════════════════════════════════════════════════════════
# GENERATE SQL
# ════════════════════════════════════════════════════════════════════════

def generate_sql():
    sql = []
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("-- MATERI PERSIAPAN UJIAN KELAS 7 — INFORMATIKA")
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("--")
    sql.append("-- Format: Kisi-kisi + Ringkasan Materi GABUNG dalam 1 dokumen per bab.")
    sql.append("-- 4 materi siap ujian (markdown, akan dirender di dashboard siswa):")
    sql.append("--   1. Bab 1: Informatika dan Penerapannya")
    sql.append("--   2. Bab 2: Berpikir Komputasional (Computational Thinking)")
    sql.append("--   3. Bab 3: Sistem Komputer")
    sql.append("--   4. Bab 4: Dampak Sosial Informatika, Keamanan Data & Literasi Digital")
    sql.append("--")
    sql.append("-- CARA RUN:")
    sql.append("-- 1. Buka Supabase Dashboard → SQL Editor → New Query")
    sql.append("-- 2. Copy SEMUA isi file ini, paste di SQL Editor")
    sql.append("-- 3. Klik Run")
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("")

    materi_list = [
        ("mat_ujian_k7_bab1",
         "Bab 1: Informatika dan Penerapannya",
         MATERI_BAB1,
         "Bab 1"),
        ("mat_ujian_k7_bab2",
         "Bab 2: Berpikir Komputasional (Computational Thinking)",
         MATERI_BAB2,
         "Bab 2"),
        ("mat_ujian_k7_bab3",
         "Bab 3: Sistem Komputer",
         MATERI_BAB3,
         "Bab 3"),
        ("mat_ujian_k7_bab4",
         "Bab 4: Dampak Sosial Informatika, Keamanan Data & Literasi Digital",
         MATERI_BAB4,
         "Bab 4"),
    ]

    for mid, mtitle, mcontent, mcat in materi_list:
        sql.append(f"-- ─── Materi: {mtitle} ───")
        sql.append("INSERT INTO \"Material\" (id, title, content, subject, \"targetKelas\", \"targetJenjang\", category, \"cpId\", \"tpId\", \"isActive\", \"mediaType\", \"createdAt\", \"updatedAt\")")
        sql.append("VALUES (")
        sql.append(f"  '{mid}',")
        sql.append(f"  {sql_str(mtitle)},")
        sql.append(f"  {sql_str(mcontent)},")
        sql.append(f"  '{SUBJECT}', '{TARGET_KELAS}', '{TARGET_JENJANG}', '{mcat}',")
        sql.append(f"  NULL, NULL, true, 'teks', NOW(), NOW()")
        sql.append(")")
        sql.append(f"ON CONFLICT (id) DO UPDATE SET title = EXCLUDED.title, content = EXCLUDED.content, category = EXCLUDED.category, \"updatedAt\" = NOW();")
        sql.append("")

    # Verifikasi
    sql.append("-- ─── VERIFIKASI ───")
    sql.append("SELECT id, title, category, LENGTH(content) AS content_length FROM \"Material\" WHERE id LIKE 'mat_ujian_k7_bab%' ORDER BY id;")
    sql.append("")
    sql.append("-- Expected output (4 rows):")
    sql.append("-- mat_ujian_k7_bab1 | Bab 1: Informatika dan Penerapannya                                       | Bab 1 | ~3000")
    sql.append("-- mat_ujian_k7_bab2 | Bab 2: Berpikir Komputasional (Computational Thinking)                  | Bab 2 | ~6500")
    sql.append("-- mat_ujian_k7_bab3 | Bab 3: Sistem Komputer                                                    | Bab 3 | ~9000")
    sql.append("-- mat_ujian_k7_bab4 | Bab 4: Dampak Sosial Informatika, Keamanan Data & Literasi Digital       | Bab 4 | ~9000")

    return "\n".join(sql)


if __name__ == "__main__":
    sql = generate_sql()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"✓ SQL generated: {OUTPUT_PATH}")
    print(f"  Total materi: 4 bab")
    print(f"  Bab 1 (Informatika & Penerapan): {len(MATERI_BAB1)} chars")
    print(f"  Bab 2 (Berpikir Komputasional): {len(MATERI_BAB2)} chars")
    print(f"  Bab 3 (Sistem Komputer): {len(MATERI_BAB3)} chars")
    print(f"  Bab 4 (Dampak Sosial & Keamanan): {len(MATERI_BAB4)} chars")
