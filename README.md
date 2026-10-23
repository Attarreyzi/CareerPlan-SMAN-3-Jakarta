# Career Planning System - SMAN 3 Jakarta (TELADAN)
**Sistem Bimbingan Karier & Rekomendasi Program Studi Berbasis AI untuk Siswa Kelas XII**

Aplikasi ini dikembangkan berdasarkan alur resmi [Flowchart Perencanaan Karier](file:///c:/Users/reali/Videos/Captures/SQL/sma%203/Fowchart_Career_Plan.pdf) dan [Proposal Proyek PPSI SMAN 3 Jakarta](file:///c:/Users/reali/Videos/Captures/SQL/sma%203/Proposal%20Final%20SMAN%203%20JAKARTA%20career%20planning%20system%20revisi%202.pdf).

---

## 🚀 Fitur Utama & Peran Pengguna

Sistem ini mendukung 3 peran pengguna (Role-Based Access Control) dengan keamanan terjamin:

### 1. Peran Siswa (Kelas XII)
* **Aktivasi Akun Mandiri:** Siswa yang baru pertama kali masuk dapat mengaktivasi akun dengan password awal dari sistem, lalu menetapkan kata sandi baru (1 kali).
* **Profil Siswa:** Input data identitas, NISN, kelas/rombel, minat awal (rumpun ilmu), dan cita-cita target profesi.
* **Nilai Rapor & Portofolio (Tahap 1):** Input nilai rapor semester 1 s.d. 5 untuk 7 mata pelajaran kunci (Matematika, Fisika, Kimia, Biologi, TIK/Informatika, B. Inggris, B. Indonesia), serta sertifikat prestasi dan kepengurusan organisasi.
* **Tes Minat RIASEC Holland (Tahap 2):** 12 butir instrumen tes minat dengan skala 1–5 untuk menentukan tipe kepribadian karier (Realistic, Investigative, Artistic, Social, Enterprising, Conventional).
* **Rekomendasi 5 Program Studi (Tahap 3):** Algoritma skoring terbobot menghitung persentase kecocokan 5 prodi teratas, dilengkapi analisis mapel kunci, peluang karier, career gap, dan tautan resmi SNPMB Kemdikbud.
* **Tanya Jawab Konselor Terkurasi (Q&A):** Pilihan pertanyaan interaktif untuk memahami perbedaan prodi, mapel pendukung SNBP, dan strategi tembus PTN favorit.
* **Draf Career Roadmap AI 4 Tahun (Tahap 4):** Panduan langkah perkuliahan tahun ke-1 hingga ke-4 yang dapat disunting langsung oleh siswa (*Ubah Draf*).
* **Ringkasan Hasil (Tahap 5):** Ringkasan akhir komprehensif yang siap dicetak/diunduh sebagai bahan konsultasi dengan Guru BK.

### 2. Peran Guru BK (Bimbingan Konseling)
* **Monitoring Seluruh Siswa XII:** Melihat daftar siswa terurut per kelas lengkap dengan rata-rata rapor, rekomendasi prodi utama, dan status aktivasi.
* **Pencarian Cepat:** Filter siswa secara instan berdasarkan nama atau kelas.
* **Detail Portofolio Siswa (Hanya Lihat / Read-Only):** Mengakses data profil, grafik nilai rapor, skor RIASEC, dan draf roadmap siswa secara aman tanpa risiko perubahan data oleh pihak luar.
* **Catatan & Validasi Konseling:** Memberikan catatan masukan dan rekomendasi jalur seleksi (SNBP / SNBT / Mandiri).

### 3. Peran Administrator
* Mengelola akun pengguna (Siswa & Guru BK), reset password awal.
* Mengelola data master program studi, fakultas, mapel relevan, dan kuota daya tampung.
* Mengelola bahan referensi resmi dan bank soal tes RIASEC.
* Dashboard bawaan Django Admin tersedia di `/admin/`.

---

## 🛠️ Arsitektur Teknologi

* **Back-End:** Python 3.14 + **Django 6.1.2** + **Django REST Framework (DRF)**
* **Database:** SQLite (Bawaan, siap migrasi ke PostgreSQL)
* **Keamanan:** Role-based Authentication, CORS Headers, Password Hashing
* **Front-End:** Responsive Modern Web (Vanilla JS + Tailwind CSS + FontAwesome + Plus Jakarta Sans)

---

## 💻 Panduan Menjalankan Aplikasi

### 1. Masuk ke Folder Backend
Buka terminal / PowerShell dan arahkan ke direktori backend:
```bash
cd "c:\Users\reali\Videos\Captures\SQL\sma 3\backend"
```

### 2. Jalankan Server Django
```bash
python manage.py runserver
```

### 3. Buka Aplikasi di Browser
Buka peramban (Chrome, Edge, Firefox) dan akses:
👉 **http://127.0.0.1:8000/**

Untuk mengakses Django Admin:
👉 **http://127.0.0.1:8000/admin/**

---

## 🔑 Kredensial Uji Coba Cepat (Demo Accounts)

| Peran | Username / NIP | Password | Keterangan |
| :--- | :--- | :--- | :--- |
| **Siswa (Aktif)** | `raditya pratama` | `password123` | Siswa XII MIPA 1 (Data lengkap rapor & RIASEC) |
| **Siswa (Belum Aktivasi)** | `Amanda Putri Lestari` | `teladan3jaya` *(default)* | Gunakan tombol **Aktivasi Akun Baru** untuk menguji alur aktivasi |
| **Guru BK** | `197805122003122001` | `bk123456` | Koordinator Guru BK (Monitoring & Read-Only Detail) |
| **Administrator** | `admin_teladan` | `admin123` | Pengelola master data & Django Admin |

---

## 📡 Daftar Endpoint REST API

| Method | Endpoint | Deskripsi |
| :--- | :--- | :--- |
| `POST` | `/api/auth/login/` | Autentikasi pengguna & pengembalian profil role |
| `POST` | `/api/auth/aktivasi/` | Aktivasi akun siswa baru & set password baru |
| `POST` | `/api/auth/profile/` | Update profil minat awal & cita-cita siswa |
| `GET` / `POST` | `/api/academic/rapor/` | Ambil & simpan nilai rapor semester 1–5 |
| `GET` / `POST` | `/api/academic/portofolio/` | Kelola sertifikat prestasi & organisasi |
| `GET` | `/api/assessment/questions/` | Daftar 12 butir soal instrumen RIASEC |
| `POST` | `/api/assessment/submit/` | Submit jawaban tes minat & hitung kode Holland |
| `GET` | `/api/recommendations/top5/` | Ambil 5 rekomendasi program studi teratas |
| `GET` / `POST` | `/api/recommendations/roadmap/` | Ambil & perbarui draf career roadmap 4 tahun |
| `GET` | `/api/counseling/students/` | Daftar monitoring siswa untuk Guru BK (dengan pencarian) |
| `GET` | `/api/counseling/student/<id>/detail/` | Detail portofolio lengkap siswa (read-only) |
| `POST` | `/api/counseling/notes/save/` | Simpan catatan evaluasi konseling Guru BK |
