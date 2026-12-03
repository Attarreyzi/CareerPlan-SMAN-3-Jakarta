---
name: sman3-ui-design
description: >-
  Panduan standar desain UI, tipografi, komponen Tailwind, dan aturan teknis template Django
  untuk frontend CareerPlan SMAN 3 Jakarta (TELADAN). Gunakan setiap kali membuat, merombak,
  atau merapikan tampilan halaman siswa, modal, maupun komponen antarmuka di folder frontend/.
---

# Standar Desain UI — CareerPlan SMAN 3 Jakarta (TELADAN)

Skill ini menjaga konsistensi visual, keterbacaan, dan struktur kode frontend di seluruh halaman `frontend/templates/` dan `frontend/static/`.

---

## 1. Palet Warna & Gaya Card

- **Warna Utama:** `teladan-navy` (`#294788`), `teladan-navyDark`, `teladan-sky`, dan kelas utilitas `student-stage-banner` / `hero-gradient-navy`.
- **Card Konten Utama:** Gunakan `bg-white rounded-3xl border border-slate-200/90 shadow-sm p-5 sm:p-6` (atau `p-6 sm:p-8` untuk card yang padat informasi).
- **Header Card Terstruktur:** Gunakan aksen garis vertikal kiri (`border-l-4 border-teladan-navy pl-3`) dengan judul tegas dan subjudul singkat yang jelas.
- **Hindari Card Gelap Bertumpuk:** Jangan menumpuk dua blok biru pekat (`student-stage-banner`) berdempetan tanpa jarak (`mt-6` / `mt-8`) atau kontras visual yang jelas.

---

## 2. Tipografi & Keterbacaan

- **Judul & Label Utama:** Gunakan `font-black` atau `font-extrabold` dengan kontras tinggi (`text-slate-900` di background terang, `text-white` di background biru).
- **Teks Deskripsi & Penjelasan:** Gunakan minimal `text-sm` (`14px`) hingga `text-[15px]` dengan `leading-relaxed` agar nyaman dibaca. Hindari `text-[10px]` / `text-[11px]` untuk paragraf penjelasan.
- **Pecah Teks Panjang:** Jika sebuah narasi terdiri dari beberapa informasi penting (misalnya minat, cita-cita, nilai rapor, skor TKA), pisahkan menjadi paragraf singkat atau grid 2 kolom (`grid-cols-1 md:grid-cols-2 gap-4`), bukan satu blok paragraf panjang.
- **Ringkas & To the Point:** Untuk daftar chip/pill (seperti *Mapel Pendukung*), tampilkan nama mapelnya saja secara langsung tanpa kalimat penjelasan panjang di dalam badge.

---

## 3. Pola Interaksi & Navigasi Siswa

- **Pemilihan Data Bertahap (Modal + Result Card):**
  - Jangan menampilkan semua opsi besar secara inline jika bisa diringkas dengan tombol aksi (misalnya **Pilih Minat**, **Mulai Kuis Minat**, **Tambah Mapel**).
  - Jangan menampilkan card hasil/output sebelum siswa benar-benar memilih dan menekan tombol simpan/konfirmasi.
- **Card Profil dengan Progres & Aksi:**
  - Tampilkan indikator progres 3 langkah (*Identitas* &rarr; *Tujuan karier* &rarr; *Minat awal*) yang otomatis berubah menjadi centang hijau saat terisi.
  - Sediakan aksi **Kosongkan** dan **Simpan** di pojok kanan atas header setiap card profil.
- **Navigasi Bawah Antar Tahap (`student-stage-nav`):**
  - **Sebelumnya:** Tampilan sekunder bersih tanpa card biru solid (hanya teks/ikon).
  - **Lanjut ke tahap berikutnya:** Tombol aksi utama berbentuk card biru solid (`var(--student-blue)`), dengan teks seragam `Lanjut ke tahap berikutnya`.
- **Chatbot Mengambang:** Gunakan tombol/panel melayang `#floatingChatbotRoot` (*Tanya Konselor AI*) dan hindari menaruh chatbox inline di dalam konten halaman.

---

## 4. Aturan Teknis Django Template & JavaScript

1. **Sintaks Django Template Language (DTL):**
   - Jangan gunakan literal list Python/Jinja2 seperti `{% for x in [1, 2, 3, 4, 5] %}`. Gunakan string `{% for x in "12345" %}` atau konteks dari backend.
2. **Keseimbangan Tag HTML:**
   - Setiap file di `frontend/templates/siswa/` yang di-include ke `index.html` **wajib** memiliki jumlah tag pembuka dan penutup `<div>` serta `<section>` yang seimbang (`diff = 0`). Tag `<div>` yang tidak tertutup akan menjebak tahap berikutnya di dalam elemen `.hidden`.
3. **Pemisahan Frontend vs Backend:**
   - Saat diminta mengubah UI saja, lakukan perubahan hanya di `frontend/` dan jangan memodifikasi file di `backend/`.
4. **Verifikasi Sebelum Selesai:**
   - Pastikan tidak ada duplikasi `id` elemen (terutama antara halaman utama dan modal/floating widget).
   - Pastikan seluruh blok `<script>` di `index.html` bebas dari error sintaks JS.

