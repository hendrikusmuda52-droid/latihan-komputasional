#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Materi Persiapan Ujian Kelas 9 — Informatika
Materi: Algoritma & Pseudocode, Keamanan Data & Digital, Cara Kerja Mesin Pencari

Konten dikonversi dari kisi-kisi & ringkasan yang diberikan user ke format
markdown yang akan dirender oleh MaterialMarkdownRenderer di dashboard siswa.

Output: download/insert_materi_ujian_k9.sql
"""

import os

OUTPUT_PATH = "/home/z/my-project/download/insert_materi_ujian_k9.sql"
SUBJECT = "Informatika"
TARGET_KELAS = "9A,9B"
TARGET_JENJANG = "SMP"


def sql_escape(text):
    """Escape single quote untuk PostgreSQL. JANGAN replace \\n — biarkan actual newline."""
    if text is None:
        return ""
    return text.replace("'", "''")


def sql_str(text):
    return f"'{sql_escape(text)}'"


# ════════════════════════════════════════════════════════════════════════
# MATERI 1: KISI-KISI SOAL INFORMATIKA KELAS 9
# ════════════════════════════════════════════════════════════════════════

MATERI_KISI_KISI = """# Kisi-Kisi Soal Informatika Kelas 9

Dokumen ini berisi kisi-kisi (blueprint) soal ujian Informatika kelas 9. Gunakan sebagai panduan untuk fokus belajar pada materi-materi yang akan diujikan.

## A. Pilihan Ganda (35 Soal)

| No | Materi Pokok | Submateri | Indikator Soal | Level | Tingkat |
|----|--------------|-----------|----------------|-------|---------|
| 1 | Algoritma & Pseudocode | Konsep Dasar Algoritma | Mengidentifikasi pengertian algoritma sebagai langkah sistematis pemecahan masalah melalui studi kasus | C1 | Mudah |
| 2 | Algoritma & Pseudocode | Struktur Percabangan | Menentukan struktur kontrol keputusan dua jalur (If-Else) berdasarkan alur logika program | C1 | Mudah |
| 3 | Algoritma & Pseudocode | Perulangan (For) | Menjelaskan cara kerja perulangan For dalam mengeksekusi perintah secara berulang | C1 | Mudah |
| 4 | Algoritma & Pseudocode | Perulangan (While) | Mengidentifikasi sintaks perulangan While untuk mengeksekusi instruksi selama kondisi terpenuhi | C1 | Mudah |
| 5 | Algoritma & Pseudocode | Rekursi | Menjelaskan konsep fungsi rekursif yang memanggil dirinya sendiri dalam penyelesaian masalah | C2 | Mudah |
| 6 | Algoritma & Pseudocode | Penelusuran Kode (Tracing) | Menentukan keluaran (output) dari potongan pseudocode percabangan sederhana | C3 | Mudah |
| 7 | Algoritma & Pseudocode | Fungsi (Function) | Menganalisis tujuan dan nilai kembalian (RETURN) dari sebuah fungsi aritmetika sederhana | C2 | Mudah |
| 8 | Algoritma & Pseudocode | Penelusuran Kode (Tracing) | Melakukan penelusuran variabel pada struktur perulangan While bersyarat untuk menentukan nilai akhir | C3 | Sedang |
| 9 | Algoritma & Pseudocode | Algoritma Pengurutan | Menentukan urutan data hasil pengurutan menaik (ascending) menggunakan metode Bubble Sort | C3 | Sedang |
| 10 | Algoritma & Pseudocode | Perulangan Tak Terbatas | Menganalisis dampak kondisi logika yang selalu bernilai benar (infinite loop) pada perulangan While | C3 | Sedang |
| 11 | Algoritma & Pseudocode | Fungsi Rekursif | Menghitung hasil akhir dari eksekusi fungsi rekursif faktorial untuk nilai masukan tertentu | C4 | Sukar |
| 12 | Algoritma & Pseudocode | Penelusuran Kode Kompleks | Menganalisis nilai keluaran akhir dari kombinasi perulangan For dan percabangan If-Else di dalamnya | C4 | Sukar |
| 13 | Keamanan Data & Digital | Kata Sandi (Password) | Mengidentifikasi karakteristik kombinasi kata sandi yang kuat dan aman | C1 | Mudah |
| 14 | Keamanan Data & Digital | Manajemen Kata Sandi | Menjelaskan fungsi utama aplikasi pengelola kata sandi (password manager) | C1 | Mudah |
| 15 | Keamanan Data & Digital | Jenis-Jenis Malware | Mengidentifikasi jenis malware yang menyamar sebagai program sah (Trojan Horse) | C1 | Mudah |
| 16 | Keamanan Data & Digital | Pencegahan Malware | Menentukan langkah pencegahan infeksi malware melalui pembaruan perangkat lunak berkala | C2 | Mudah |
| 17 | Keamanan Data & Digital | Keamanan Jaringan | Mengidentifikasi fungsi firewall dalam membatasi lalu lintas akses jaringan yang tidak sah | C1 | Mudah |
| 18 | Keamanan Data & Digital | Penanganan Malware | Menentukan tindakan pertama yang tepat saat perangkat terindikasi terinfeksi malware | C2 | Mudah |
| 19 | Keamanan Data & Digital | Privasi Jaringan Publik | Menjelaskan fungsi enkripsi data pada penggunaan Virtual Private Network (VPN) di jaringan Wi-Fi publik | C2 | Mudah |
| 20 | Keamanan Data & Digital | Rekayasa Sosial (Phishing) | Menentukan tindakan aman saat menerima surel (email) mencurigakan yang meminta data pribadi | C2 | Mudah |
| 21 | Keamanan Data & Digital | Analisis Ancaman Siber | Menganalisis jenis serangan siber (ransomware / phishing) berdasarkan skenario penyanderaan data | C3 | Sedang |
| 22 | Keamanan Data & Digital | Rekam Jejak Digital | Mengevaluasi risiko penyebaran informasi pribadi secara terbuka terhadap rekam jejak digital pasif dan aktif | C3 | Sedang |
| 23 | Keamanan Data & Digital | Autentikasi & Enkripsi | Menganalisis pentingnya autentikasi dua faktor (2FA) dalam mengamankan akun meskipun kata sandi bocor | C4 | Sukar |
| 24 | Cara Kerja Mesin Pencari | Tahapan Mesin Pencari | Mengidentifikasi tahap awal cara kerja mesin pencari dalam mengumpulkan data web (crawling) | C1 | Mudah |
| 25 | Cara Kerja Mesin Pencari | Jenis Mesin Pencari | Mengklasifikasikan Google sebagai contoh mesin pencari umum (general search engine) | C1 | Mudah |
| 26 | Cara Kerja Mesin Pencari | Proses Indexing | Menjelaskan pengertian proses indexing sebagai penyimpanan data halaman web ke basis data | C1 | Mudah |
| 27 | Cara Kerja Mesin Pencari | Operator Boolean (AND) | Menentukan fungsi operator logika AND dalam menggabungkan dua kata kunci pencarian | C2 | Mudah |
| 28 | Cara Kerja Mesin Pencari | Operator Frasa | Menjelaskan fungsi tanda kutip ganda untuk mencari frasa kata kunci yang persis sama | C2 | Mudah |
| 29 | Cara Kerja Mesin Pencari | Cara Kerja Crawler | Mengidentifikasi peran bot (spider/crawler) dalam menelusuri tautan antarhalaman di internet | C1 | Mudah |
| 30 | Cara Kerja Mesin Pencari | Pencarian Visual | Menjelaskan cara kerja fitur pencarian gambar (reverse image search) untuk menemukan sumber visual serupa | C2 | Sedang |
| 31 | Cara Kerja Mesin Pencari | Operator Logika | Membedakan istilah yang termasuk dan bukan termasuk operator logika standar pada mesin pencari | C2 | Sedang |
| 32 | Cara Kerja Mesin Pencari | Operator Pencarian Lanjutan | Menerapkan operator site: untuk membatasi pencarian pada domain situs web tertentu | C3 | Sedang |
| 33 | Cara Kerja Mesin Pencari | Mesin Pencari Khusus | Menentukan penggunaan mesin pencari akademik (seperti Google Scholar) untuk mencari literatur ilmiah | C2 | Sedang |
| 34 | Cara Kerja Mesin Pencari | Kombinasi Operator | Merancang kueri pencarian menggunakan kombinasi tanda kutip, operator negatif, dan site: | C4 | Sukar |
| 35 | Cara Kerja Mesin Pencari | Algoritma Ranking | Menganalisis faktor-faktor yang memengaruhi peringkat (ranking) halaman web pada hasil pencarian | C4 | Sukar |

## B. Soal Isian Pendapat / Uraian Kritis (5 Soal)

| No | Materi Pokok | Indikator Soal | Level | Tingkat |
|----|--------------|----------------|-------|---------|
| 1 | Algoritma & Pseudocode | Mengemukakan pendapat tentang efisiensi penggunaan struktur perulangan dibandingkan penulisan kode berulang secara manual | C5 | Sedang |
| 2 | Keamanan Data & Digital | Memberikan argumen mengenai risiko keamanan bertransaksi finansial melalui jaringan Wi-Fi publik tanpa enkripsi | C5 | Sedang |
| 3 | Keamanan Data & Digital | Mengevaluasi dampak jangka panjang rekam jejak digital di media sosial terhadap masa depan pendidikan dan karier | C5 | Sukar |
| 4 | Cara Kerja Mesin Pencari | Menjelaskan alasan perlunya memverifikasi kredibilitas informasi meskipun berada di peringkat teratas hasil mesin pencari | C5 | Sukar |
| 5 | Cara Kerja Mesin Pencari | Mengemukakan pandangan kritis tentang keseimbangan kemudahan fitur pencarian modern (suara/gambar) dengan kewaspadaan privasi data | C5 | Sedang |

Catatan: Level kognitif C1 = ingat, C2 = paham, C3 = terapkan, C4 = analisis, C5 = evaluasi.
"""

# ════════════════════════════════════════════════════════════════════════
# MATERI 2: ALGORITMA DAN PSEUDOCODE
# ════════════════════════════════════════════════════════════════════════

MATERI_ALGORITMA = """# Materi Belajar: Algoritma dan Pseudocode

## 1. Pengertian Algoritma dan Pseudocode

- **Algoritma**: Urutan langkah-langkah logis dan sistematis yang disusun untuk menyelesaikan suatu masalah.
- **Pseudocode**: Cara penulisan algoritma yang menyerupai bahasa pemrograman, tetapi menggunakan bahasa manusia yang ringkas agar mudah dibaca sebelum diterjemahkan ke bahasa pemrograman asli.

Contoh:

```
INPUT nilai
IF nilai >= 75 THEN
    PRINT "Lulus"
ELSE
    PRINT "Remedial"
END IF
```

## 2. Struktur Kontrol dalam Pseudocode

### Percabangan (If-Else)

Digunakan untuk mengambil keputusan berdasarkan syarat tertentu.

```
IF nilai >= 75 THEN
    PRINT "Lulus"
ELSE
    PRINT "Remedial"
END IF
```

Logika:
- Jika `nilai >= 75` → cetak "Lulus"
- Jika tidak → cetak "Remedial"

### Perulangan (For dan While)

**For**: Mengulang perintah sejumlah kali yang sudah diketahui batasnya.

```
FOR i FROM 1 TO 5
    PRINT i
END FOR
```

Output: 1, 2, 3, 4, 5 (5 iterasi)

**While**: Mengulang perintah terus-menerus selama kondisi bernilai benar (True).

```
i = 1
WHILE i <= 5
    PRINT i
    i = i + 1
END WHILE
```

Output: 1, 2, 3, 4, 5 (berhenti saat i > 5)

### Infinite Loop (Perulangan Tak Terbatas)

Kondisi perulangan tak terbatas yang terjadi jika syarat While selalu benar dan tidak pernah berubah menjadi salah.

Contoh infinite loop:

```
i = 1
WHILE i > 0
    PRINT i
    i = i + 1
END WHILE
```

Penyebab: `i > 0` selalu True karena `i` terus bertambah. Program tidak pernah berhenti.

Cara mencegah: Pastikan ada kondisi yang membuat syarat While menjadi False di suatu titik.

## 3. Fungsi (Function) dan Rekursi

### Fungsi (Function)

Blok kode terpisah yang menerima masukan (parameter), memprosesnya, dan mengembalikan hasil menggunakan kata kunci `RETURN`.

Contoh fungsi aritmetika:

```
FUNCTION tambah(a, b)
    hasil = a + b
    RETURN hasil
END FUNCTION

// Pemanggilan:
PRINT tambah(3, 5)   // Output: 8
```

Tujuan fungsi:
- Modularitas: pecah program besar jadi modul kecil
- Reusability: fungsi bisa dipanggil berulang kali
- Maintainability: mudah diperbaiki dan dites

### Rekursi

Teknik pemrograman di mana sebuah fungsi memanggil dirinya sendiri hingga mencapai kondisi berhenti (base case).

Contoh Faktorial (5!):

```
FUNCTION faktorial(n)
    IF n <= 1 THEN
        RETURN 1
    ELSE
        RETURN n * faktorial(n - 1)
    END IF
END FUNCTION
```

Eksekusi `faktorial(5)`:

```
5 * faktorial(4)
  4 * faktorial(3)
    3 * faktorial(2)
      2 * faktorial(1)
        RETURN 1   (base case)
      = 2 * 1 = 2
    = 3 * 2 = 6
  = 4 * 6 = 24
= 5 * 24 = 120
```

Hasil: `5 x 4 x 3 x 2 x 1 = 120`

Penting: Setiap fungsi rekursif WAJIB punya base case (kondisi berhenti). Tanpa base case = infinite recursion = program crash (stack overflow).

## 4. Pengurutan Data (Bubble Sort)

Bubble Sort bekerja dengan membandingkan dua elemen bersebelahan dan menukarnya jika urutannya salah hingga seluruh data terurut.

Contoh: Urutkan `[5, 2, 8, 1]` secara ascending (terkecil ke terbesar).

**Iterasi 1:**

```
[5, 2, 8, 1]  →  bandingkan 5,2  →  5 > 2  →  TUKAR
[2, 5, 8, 1]  →  bandingkan 5,8  →  5 < 8  →  TETAP
[2, 5, 8, 1]  →  bandingkan 8,1  →  8 > 1  →  TUKAR
[2, 5, 1, 8]  ←  akhir iterasi 1 (8 sudah di posisi benar)
```

**Iterasi 2:**

```
[2, 5, 1, 8]  →  bandingkan 2,5  →  2 < 5  →  TETAP
[2, 5, 1, 8]  →  bandingkan 5,1  →  5 > 1  →  TUKAR
[2, 1, 5, 8]  ←  akhir iterasi 2
```

**Iterasi 3:**

```
[2, 1, 5, 8]  →  bandingkan 2,1  →  2 > 1  →  TUKAR
[1, 2, 5, 8]  ←  akhir iterasi 3 — DATA SUDAH TERURUT
```

Hasil akhir: `[1, 2, 5, 8]`

Ciri khas Bubble Sort:
- Setiap iterasi, elemen terbesar "naik" ke posisi akhir (seperti gelembung / bubble)
- Kompleksitas waktu: O(n²) — lambat untuk data besar
- Stabil: elemen yang sama nilainya tetap di urutan relatif yang sama

## 5. Penelusuran Kode (Code Tracing)

Penelusuran kode = melacak perubahan variabel langkah demi langkah untuk menentukan output akhir.

Contoh tracing For + If-Else:

```
total = 0
FOR i FROM 1 TO 5
    IF i MOD 2 = 0 THEN
        total = total + i
    END IF
END FOR
PRINT total
```

Tracing:

| i | i MOD 2 | Kondisi | total |
|---|---------|---------|-------|
| 1 | 1 | False | 0 |
| 2 | 0 | True → total = 0 + 2 | 2 |
| 3 | 1 | False | 2 |
| 4 | 0 | True → total = 2 + 4 | 6 |
| 5 | 1 | False | 6 |

Output: `6` (penjumlahan bilangan genap dari 1-5: 2+4=6)

Tips tracing:
- Buat tabel variabel
- Update nilai setiap baris dieksekusi
- Catat kondisi True/False untuk percabangan
- Perhatikan perubahan counter di perulangan
"""

# ════════════════════════════════════════════════════════════════════════
# MATERI 3: REKAM JEJAK DIGITAL DAN KEAMANAN DATA
# ════════════════════════════════════════════════════════════════════════

MATERI_KEAMANAN = """# Materi Belajar: Rekam Jejak Digital dan Keamanan Data

## 1. Keamanan Akun dan Kata Sandi

### Kata Sandi Kuat

Kata sandi yang kuat memiliki karakteristik:
- Minimal 8-12 karakter
- Menggabungkan huruf besar (A-Z), huruf kecil (a-z), angka (0-9), dan simbol (!@#$%^&*)
- Hindari informasi pribadi: nama sendiri, tanggal lahir, nama hewan peliharaan
- Hindari kata umum: "password", "123456", "qwerty"

Contoh kata sandi lemah: `andi2008` (nama + tahun lahir, mudah ditebak)
Contoh kata sandi kuat: `K!s4#mEmB1r4` (campuran huruf besar-kecil, angka, simbol, panjang 12)

### Password Manager

Aplikasi brankas digital untuk menyimpan dan mengelola berbagai kata sandi unik secara terenkripsi.

Keuntungan:
- Cukup mengingat 1 master password untuk membuka brankas
- Generate kata sandi kuat otomatis
- Isi kata sandi otomatis di website (auto-fill)
- Kata sandi tersimpan terenkripsi (encrypted)

Contoh aplikasi: Bitwarden, 1Password, LastPass, KeePass.

### Autentikasi Dua Faktor (2FA)

Lapisan keamanan tambahan setelah memasukkan kata sandi. Bentuk 2FA:
- **Kode OTP via SMS**: 6-digit dikirim ke nomor HP
- **Aplikasi autentikator**: Google Authenticator, Authy (generate kode 30 detik)
- **Biometrik**: sidik jari, wajah
- **Hardware key**: YubiKey, Titan Security Key

Mengapa 2FA penting? Bahkan jika kata sandi bocor, peretas tetap tidak bisa login tanpa faktor kedua.

## 2. Ancaman Siber (Malware dan Phishing)

### Trojan Horse (Kuda Troya)

Malware yang menyamar seolah-olah aplikasi atau file resmi yang bermanfaat untuk menipu pengguna agar menginstalnya.

Contoh kasus: Siswa mendownload "GameGratis.exe" dari situs tidak resmi. Setelah diinstal, ternyata game-nya jalan, tapi di latar belakang malware mencuri data. Game = tipuan, malware = tujuan asli.

### Ransomware

Malware yang mengunci/mengenkripsi seluruh file korban dan meminta uang tebusan (ransom) untuk membuka kembali.

Contoh kasus: Seluruh file di komputer berubah ekstensi jadi `.locked`. Muncul pesan: "Bayar 0.5 Bitcoin dalam 72 jam atau file dihapus permanen."

Skenario serangan ransomware: data disandera → korban diperas → bahkan jika dibayar, tidak ada jaminan file dibuka.

### Phishing

Upaya penipuan melalui email, pesan, atau situs palsu untuk mencuri data sensitif (kata sandi, PIN, nomor kartu kredit).

Ciri email phishing:
- Alamat pengirim mirip tapi tidak persis (bank-mandiri@gmail.com, bukan @bankmandiri.co.id)
- Tautan menuju situs palsu (cek URL sebelum klik)
- Bahasa mendesak: "Akun diblokir dalam 24 jam!"
- Minta data sensitif via email (bank asli tidak pernah minta PIN via email)

Tindakan aman saat email mencurigakan:
- Jangan klik tautan atau buka lampiran
- Verifikasi via channel resmi (telepon bank langsung)
- Hapus email tersebut
- Laporkan ke tim IT / pihak berwajib

## 3. Perlindungan Perangkat dan Jaringan

### Firewall

Sistem penyaring lalu lintas jaringan yang memblokir akses ilegal dari luar ke dalam perangkat/jaringan.

Analogi: Firewall seperti satpam di gerbang gedung. Setiap orang (data) yang mau masuk/keluar diperiksa. Yang diizinkan lewat, yang mencurigakan diblokir.

Jenis firewall:
- Personal firewall: bawaan OS (Windows Defender Firewall, macOS Firewall)
- Network firewall: hardware di gerbang jaringan kantor/sekolah

### VPN (Virtual Private Network)

Menciptakan jalur koneksi terenkripsi sehingga data tetap aman dan rahasia saat menggunakan Wi-Fi publik.

Mengapa VPN penting di Wi-Fi publik?
- Wi-Fi kafe/bandara sering tidak terenkripsi
- Peretas di jaringan yang sama bisa intip (packet sniffing)
- VPN enkripsi semua data → walaupun diintip, isinya tidak bisa dibaca

Cara kerja VPN:

```
[Perangkat Anda] --(terenkripsi)--> [Server VPN] --(terbuka)--> [Internet]
```

Pengintip hanya lihat data terenkripsi dari perangkat ke server VPN.

### Langkah Saat Terkena Malware

1. **Putuskan koneksi internet** — mencegah malware menyebar atau mengirim data
2. **Perbarui basis data antivirus** — supaya bisa kenali malware terbaru
3. **Jalankan pemindaian penuh (full scan)** — cari dan hapus malware
4. **Hapus file terinfeksi** atau karantina
5. **Ganti semua kata sandi** yang tersimpan di perangkat (jaga-jaga sudah dicuri)
6. **Backup data penting** yang belum terinfeksi

Tindakan pertama yang PALING penting: **putuskan internet**.

## 4. Rekam Jejak Digital (Digital Footprint)

### Pengertian

Setiap unggahan, komentar, atau riwayat pencarian meninggalkan jejak permanen di internet yang dapat memengaruhi reputasi akademik maupun karier di masa depan.

### Jenis Rekam Jejak Digital

**Active Footprint** (jejak aktif) — sengaja dibuat user:
- Posting di media sosial
- Komentar di YouTube/blog
- Upload foto/video
- Review produk

**Passive Footprint** (jejak pasif) — dibuat tanpa sadar:
- Cookies website
- Log pencarian Google
- Riwayat lokasi GPS
- Data browsing yang dikumpulkan advertiser

### Dampak Jangka Panjang

- **Saat apply sekolah/kampus**: admissions officer bisa cek media sosial
- **Saat apply kerja**: HRD sering stalk LinkedIn, Instagram, Twitter
- **Saat apply beasiswa**: reputasi online bisa jadi pertimbangan
- **Saat apply visa/kewarganegaraan**: imigrasi cek jejak digital

### Tips Mengelola Rekam Jejak Digital

1. Sebelum posting, tanya: "Apakah ini pantas dilihat calon guru/HRD/ortu?"
2. Hapus postingan lama yang tidak pantas
3. Periksa pengaturan privasi media sosial
4. Jangan share informasi sensitif (alamat, nomor HP, kartu keluarga)
5. Google diri sendiri secara berkala (self-search)
6. Hindari drama/konflik online yang bisa viral
"""

# ════════════════════════════════════════════════════════════════════════
# MATERI 4: CARA KERJA MESIN PENCARI
# ════════════════════════════════════════════════════════════════════════

MATERI_MESIN_PENCARI = """# Materi Belajar: Cara Kerja Mesin Pencari

## 1. Tiga Tahap Utama Cara Kerja Mesin Pencari

### Tahap 1: Crawling (Perayapan)

Bot otomatis yang disebut crawler atau spider menjelajahi halaman-halaman web di internet melalui tautan.

Cara kerja crawler:
- Mulai dari sejumlah URL awal (seed)
- Baca halaman, ekstrak semua tautan (link) di dalamnya
- Kunjungi tautan-tautan tersebut, ekstrak tautan lagi
- Berlanjut secara rekursif (seperti laba-laba di jaring)

Peran crawler: menemukan halaman baru dan mendeteksi perubahan halaman lama.

### Tahap 2: Indexing (Pengindeksan)

Menyimpan, mengelompokkan, dan mengorganisasi data hasil crawling ke dalam basis data raksasa (indeks).

Yang diindeks:
- Teks halaman
- Judul, meta tag
- Gambar (alt text)
- Struktur HTML
- Tautan masuk dan keluar

Analogi: Indexing seperti membuat daftar isi perpustakaan raksasa. Saat user cari "fotografi", mesin pencari tidak perlu baca semua buku — cukup cek indeks, tahu buku mana yang bahas fotografi.

### Tahap 3: Ranking (Pemeringkatan)

Menyusun urutan hasil pencarian paling relevan untuk ditampilkan kepada pengguna.

Faktor yang memengaruhi ranking:
- **Relevansi kata kunci**: seberapa cocok kata kunci user dengan konten halaman
- **Kualitas konten**: panjang, keunikan, kebaruan
- **Kredibilitas situs**: otoritas domain (.gov, .edu lebih kredibel), backlink
- **User experience**: kecepatan loading, mobile-friendly
- **Lokasi user**: hasil berbeda untuk user di Indonesia vs USA
- **Riwayat pencarian user**: personalisasi hasil

Algoritma Google (PageRank, Hummingbird, BERT) terus diupdate untuk meningkatkan kualitas hasil.

## 2. Operator Pencarian Lanjutan (Advanced Search)

### Operator AND

Menampilkan hasil yang memuat semua kata kunci yang dicari.

Contoh: `fotografi landscape` = `fotografi AND landscape`

Hasil: hanya halaman yang mengandung kedua kata "fotografi" DAN "landscape".

### Operator OR

Menampilkan hasil yang memuat salah satu kata kunci.

Contoh: `fotografi OR videografi`

Hasil: halaman yang mengandung "fotografi" ATAU "videografi" (atau keduanya).

### Tanda Kutip (" ")

Mencari frasa kata kunci yang persis sama urutannya.

Contoh: `"keamanan siber nasional"`

Hasil: hanya halaman yang mengandung frasa "keamanan siber nasional" persis (urutan kata harus sama).

Tanpa tanda kutip: hasil bisa "keamanan", "siber", "nasional" di posisi acak.

### Tanda Minus (-)

Mengecualikan kata tertentu dari hasil pencarian.

Contoh: `virus -corona`

Hasil: halaman tentang virus (biologi, komputer), TAPI tidak yang menyebut "corona".

### Operator site:

Membatasi pencarian hanya pada domain atau situs web tertentu.

Contoh: `jadwal ujian site:kemdikbud.go.id`

Hasil: hanya halaman di domain `kemdikbud.go.id` yang mengandung "jadwal ujian".

### Operator filetype:

Mencari jenis dokumen spesifik.

Contoh: `modul informatika filetype:pdf`

Hasil: file PDF (bukan HTML) yang mengandung "modul informatika".

Format yang didukung: pdf, doc, docx, xls, xlsx, ppt, pptx, txt, rtf.

## 3. Kombinasi Operator

Operator bisa dikombinasikan untuk pencarian presisi.

Contoh 1: Cari modul PDF tentang algoritma dari situs kampus

```
modul algoritma site:ac.id filetype:pdf
```

Contoh 2: Cari berita terbaru tentang keamanan siber, kecuali dari situs berita tertentu

```
"keamanan siber" 2026 -site:detik.com -site:kompas.com
```

Contoh 3: Cari literatur ilmiah tentang rekursi

```
recursion algorithm site:scholar.google.com
```

## 4. Fitur Pencarian Modern

### Pencarian Gambar (Reverse Image Search)

Mengunggah gambar untuk menemukan sumber asli atau gambar serupa.

Cara pakai:
- Google Images → klik ikon kamera → upload gambar / paste URL gambar
- Hasil: website yang pakai gambar itu, gambar serupa, resolusi lebih tinggi

Manfaat:
- Verifikasi keaslian foto (cek apakah AI-generated atau edited)
- Cari sumber asli meme/foto viral
- Identifikasi produk/objek dalam gambar

### Pencarian Suara (Voice Search)

Melakukan pencarian menggunakan perintah suara melalui asisten virtual.

Cara pakai: klik ikon mikrofon di Google Search, lalu ucapkan kata kunci.

Contoh: "OK Google, cari resep nasi goreng"

Kelebihan: praktis di mobile, natural language (bisa pakai kalimat lengkap)
Kekurangan: perlu mikrofon, bisa salah dengar di lingkungan bising

### Mesin Pencari Khusus

Mesin pencari untuk kebutuhan spesifik.

Contoh:
- **Google Scholar** (scholar.google.com): jurnal ilmiah, paper akademik
- **YouTube Search**: video
- **Pinterest Search**: gambar inspirasi
- **Wolfram Alpha**: komputasi matematika, data faktual
- **Shodan**: cari perangkat IoT (Internet of Things) yang terhubung internet

## 5. Verifikasi Kredibilitas Informasi

### Mengapa Perlu Verifikasi?

Mesin pencari ranking berdasarkan relevansi + popularitas, BUKAN kebenaran. Halaman di peringkat #1 bisa saja:
- Berita palsu (hoax)
- Opini subjektif
- Konten sponsor (iklan)
- Informasi kedaluwarsa

### Cara Verifikasi

1. **Cek sumbernya**: siapa penulis? Apakah ahli di bidang itu?
2. **Cek tanggal**: apakah informasi masih relevan/terbaru?
3. **Cross-check**: bandingkan dengan sumber lain yang kredibel
4. **Cek domain**: .gov, .edu, .ac.id lebih kredibel dari blog random
5. **Cek referensi**: apakah ada daftar pustaka / link sumber?
6. **Cek bias**: apakah penulis punya kepentingan tertentu?

### Tips Pencarian Akademik

- Gunakan Google Scholar, bukan Google biasa
- Gunakan operator `filetype:pdf` untuk cari paper
- Cari di repository kampus (eprints, digilib, dst)
- Gunakan keyword bahasa Inggris untuk literatur internasional

## 6. Tips Mengerjakan Soal Isian Pendapat

Untuk soal uraian kritis (C5 - evaluasi), struktur jawaban yang baik:

### Struktur 3 Bagian

**Bagian 1: Sikap / Pendapat yang Jelas**

- Setuju / Tidak Setuju
- Efektif / Tidak Efektif
- Setuju dengan kondisi / Setuju dengan syarat

**Bagian 2: Minimal 2 Alasan Logis (mengacu konsep materi)**

- Alasan 1: [konsep materi] + [kaitan dengan kasus]
- Alasan 2: [konsep materi] + [kaitan dengan kasus]

**Bagian 3: 1 Contoh Konkret dari Kehidupan Sehari-hari**

- Skenario nyata yang mendukung argumen
- Bisa pengalaman pribadi atau kasus publik

### Contoh Jawaban

Soal: "Jelaskan risiko bertransaksi finansial via Wi-Fi publik tanpa enkripsi."

**Sikap**: Sangat berisiko dan tidak disarankan.

**Alasan 1**: Wi-Fi publik umumnya tidak terenkripsi, sehingga peretas di jaringan yang sama bisa melakukan packet sniffing (menyadap paket data). Data sensitif seperti nomor kartu kredit dan OTP bisa terbaca plain text.

**Alasan 2**: Tanpa VPN, koneksi langsung dari perangkat ke server bank melewati jaringan publik. Peretas bisa melakukan man-in-the-middle attack, menyamar sebagai server bank untuk mencuri data login.

**Contoh**: Kasus tahun 2023, seseorang melakukan transfer bank di kafe dengan Wi-Fi gratis. Beberapa jam kemudian, saldo rekeningnya hilang karena peretas berhasil menyadap data login. Solusi: gunakan VPN atau mobile data untuk transaksi finansial.
"""


# ════════════════════════════════════════════════════════════════════════
# GENERATE SQL
# ════════════════════════════════════════════════════════════════════════

def generate_sql():
    sql = []
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("-- MATERI PERSIAPAN UJIAN KELAS 9 — INFORMATIKA")
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("--")
    sql.append("-- 4 materi siap ujian (markdown, akan dirender di dashboard siswa):")
    sql.append("--   1. Kisi-Kisi Soal Informatika (35 PG + 5 uraian)")
    sql.append("--   2. Algoritma dan Pseudocode")
    sql.append("--   3. Rekam Jejak Digital dan Keamanan Data")
    sql.append("--   4. Cara Kerja Mesin Pencari")
    sql.append("--")
    sql.append("-- CARA RUN:")
    sql.append("-- 1. Buka Supabase Dashboard → SQL Editor → New Query")
    sql.append("-- 2. Copy SEMUA isi file ini, paste di SQL Editor")
    sql.append("-- 3. Klik Run")
    sql.append("-- ════════════════════════════════════════════════════════════════════════")
    sql.append("")

    materi_list = [
        ("mat_ujian_k9_kisi_kisi",
         "Kisi-Kisi Soal Informatika Kelas 9",
         MATERI_KISI_KISI,
         "Kisi-Kisi"),
        ("mat_ujian_k9_algoritma",
         "Materi Belajar: Algoritma dan Pseudocode",
         MATERI_ALGORITMA,
         "Algoritma"),
        ("mat_ujian_k9_keamanan",
         "Materi Belajar: Rekam Jejak Digital dan Keamanan Data",
         MATERI_KEAMANAN,
         "Keamanan"),
        ("mat_ujian_k9_mesin_pencari",
         "Materi Belajar: Cara Kerja Mesin Pencari",
         MATERI_MESIN_PENCARI,
         "Mesin Pencari"),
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
    sql.append("SELECT id, title, category, LENGTH(content) AS content_length FROM \"Material\" WHERE id LIKE 'mat_ujian_k9_%' ORDER BY id;")
    sql.append("")
    sql.append("-- Expected output (4 rows):")
    sql.append("-- mat_ujian_k9_algoritma     | Materi Belajar: Algoritma dan Pseudocode               | Algoritma      | ~5000")
    sql.append("-- mat_ujian_k9_kisi_kisi     | Kisi-Kisi Soal Informatika Kelas 9                      | Kisi-Kisi      | ~4000")
    sql.append("-- mat_ujian_k9_keamanan      | Materi Belajar: Rekam Jejak Digital dan Keamanan Data   | Keamanan       | ~4500")
    sql.append("-- mat_ujian_k9_mesin_pencari | Materi Belajar: Cara Kerja Mesin Pencari                | Mesin Pencari  | ~5000")

    return "\n".join(sql)


if __name__ == "__main__":
    sql = generate_sql()
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sql)
    print(f"✓ SQL generated: {OUTPUT_PATH}")
    print(f"  Total materi: 4")
    print(f"  Materi 1 (Kisi-Kisi): {len(MATERI_KISI_KISI)} chars")
    print(f"  Materi 2 (Algoritma): {len(MATERI_ALGORITMA)} chars")
    print(f"  Materi 3 (Keamanan): {len(MATERI_KEAMANAN)} chars")
    print(f"  Materi 4 (Mesin Pencari): {len(MATERI_MESIN_PENCARI)} chars")
