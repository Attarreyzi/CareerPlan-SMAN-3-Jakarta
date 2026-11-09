# -*- coding: utf-8 -*-
import base64
import os

docx_path = r"C:\Users\reali\Videos\Captures\SQL\sma 3\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx"
with open(docx_path, "rb") as f:
    b64_data = base64.b64encode(f.read()).decode("utf-8")

html_content = f'''<!DOCTYPE html>
<html lang="id">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Download Dokumen Master Bimbingan Konseling - SMAN 3 Jakarta</title>
  <!-- Tailwind CSS -->
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Google Fonts -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <!-- Font Awesome Icons -->
  <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css">
  <script>
    tailwind.config = {{
      theme: {{
        extend: {{
          fontFamily: {{
            sans: ['Plus Jakarta Sans', 'sans-serif'],
          }},
          colors: {{
            teladan: {{
              navy: '#152c6b',
              navyDark: '#0e1d45',
              sky: '#70bde7',
              gold: '#d98b2b',
              surface: '#f8fafc'
            }}
          }}
        }}
      }}
    }}
  </script>
</head>
<body class="bg-slate-100 font-sans text-slate-800 min-h-screen py-10 px-4 sm:px-6 lg:px-8">

  <div class="max-w-4xl mx-auto space-y-8">

    <!-- Header Dokumen -->
    <header class="bg-gradient-to-r from-[#0e1d45] via-[#152c6b] to-[#1e3a8a] text-white rounded-3xl p-6 sm:p-8 shadow-xl relative overflow-hidden border border-white/10">
      <div class="flex flex-col sm:flex-row items-center justify-between gap-6 relative z-10">
        <div class="space-y-2 text-center sm:text-left">
          <div class="inline-flex items-center space-x-2 px-3 py-1 rounded-full bg-white/10 text-teladan-sky text-xs font-bold uppercase tracking-wider backdrop-blur-md">
            <i class="fa-solid fa-file-word"></i>
            <span>Dokumen Master Resmi Bimbingan Konseling</span>
          </div>
          <h1 class="text-2xl sm:text-3xl font-black tracking-tight text-white">
            Portal Unduh Dokumen Pembobotan &amp; Rekomendasi Prodi SNBP
          </h1>
          <p class="text-sm text-slate-300 max-w-2xl">
            Satuan Dokumen Master Komprehensif untuk Guru BK, Tim IT, Siswa, dan Sekolah. Format Word (.docx) formal Hitam &amp; Putih siap cetak.
          </p>
        </div>
        <div class="flex-shrink-0">
          <div class="w-16 h-16 rounded-2xl bg-white/10 border border-white/20 flex items-center justify-center text-3xl text-white shadow-inner">
            <i class="fa-solid fa-file-arrow-down"></i>
          </div>
        </div>
      </div>
    </header>

    <!-- Card Aksi Download Utama -->
    <div class="bg-white rounded-3xl p-6 sm:p-8 shadow-sm border border-slate-200 space-y-6">
      <div class="flex flex-col md:flex-row md:items-center justify-between gap-6 border-b border-slate-100 pb-6">
        <div>
          <span class="text-xs font-black uppercase text-blue-600 tracking-wider">File Word (.docx) Resmi</span>
          <h2 class="text-xl sm:text-2xl font-black text-slate-900 mt-1">
            LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx
          </h2>
          <p class="text-xs text-slate-500 mt-1">
            Ukuran: ~42.5 KB &bull; Format: Microsoft Word 2016-2024 (.docx) &bull; Standar: Hitam Putih Formal SNBP
          </p>
        </div>
        <div class="flex flex-col sm:flex-row items-stretch sm:items-center gap-3 flex-shrink-0">
          <!-- Tombol Download Langsung (Offline / Base64) -->
          <button onclick="downloadDocxBase64()" class="inline-flex items-center justify-center space-x-2.5 px-6 py-3.5 rounded-2xl bg-teladan-navy hover:bg-teladan-navyDark text-white text-sm font-extrabold shadow-md hover:shadow-lg transition-all transform active:scale-95 cursor-pointer">
            <i class="fa-solid fa-cloud-arrow-down text-base"></i>
            <span>Unduh Dokumen Word Sekarang</span>
          </button>
        </div>
      </div>

      <!-- Pilihan Link Download Alternatif -->
      <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 pt-2">
        <a href="http://127.0.0.1:8000/download-laporan-lengkap/" target="_blank" class="p-4 rounded-2xl bg-slate-50 hover:bg-blue-50/60 border border-slate-200 hover:border-blue-300 transition-all flex items-center space-x-3.5 group">
          <div class="w-10 h-10 rounded-xl bg-blue-100 text-teladan-navy flex items-center justify-center text-lg flex-shrink-0 group-hover:scale-110 transition-transform">
            <i class="fa-solid fa-server"></i>
          </div>
          <div>
            <h4 class="text-xs font-bold text-slate-900 group-hover:text-blue-800">Unduh via Server Django (Port 8000)</h4>
            <p class="text-[11px] text-slate-500 mt-0.5">http://127.0.0.1:8000/download-laporan-lengkap/</p>
          </div>
        </a>

        <a href="http://127.0.0.1:8000/static/docs/LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx" target="_blank" class="p-4 rounded-2xl bg-slate-50 hover:bg-blue-50/60 border border-slate-200 hover:border-blue-300 transition-all flex items-center space-x-3.5 group">
          <div class="w-10 h-10 rounded-xl bg-slate-200 text-slate-700 flex items-center justify-center text-lg flex-shrink-0 group-hover:scale-110 transition-transform">
            <i class="fa-solid fa-folder-open"></i>
          </div>
          <div>
            <h4 class="text-xs font-bold text-slate-900 group-hover:text-blue-800">Unduh via Static Asset Web</h4>
            <p class="text-[11px] text-slate-500 mt-0.5">/static/docs/...DOCX</p>
          </div>
        </a>
      </div>
    </div>

    <!-- Rangkuman Isi Dokumen Master -->
    <div class="bg-white rounded-3xl p-6 sm:p-8 shadow-sm border border-slate-200 space-y-6">
      <div class="flex items-center space-x-3 border-b border-slate-100 pb-4">
        <div class="w-9 h-9 rounded-xl bg-blue-50 text-teladan-navy flex items-center justify-center text-sm font-black">
          <i class="fa-solid fa-list-check"></i>
        </div>
        <div>
          <h3 class="text-base sm:text-lg font-black text-slate-900">Daftar Isi &amp; Cakupan Dokumen Master yang Disatukan</h3>
          <p class="text-xs text-slate-500">Seluruh materi metodologi, panduan bimbingan konseling, dan master data telah dirangkum dalam 5 BAB lengkap.</p>
        </div>
      </div>

      <div class="space-y-4 text-xs sm:text-sm">
        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-1.5">
          <span class="font-black text-slate-900 uppercase tracking-wider text-[11px] block">BAB I &bull; Panduan Strategis Layanan Bimbingan Konseling (BK)</span>
          <p class="text-slate-600 leading-relaxed">
            Menjelaskan filosofi <strong>Dua Jalur (Dual Track)</strong>: Jalur 1 (Aspiratif / Minat Awal Siswa) untuk Pilihan 1 Impian, dan Jalur 2 (Realistis / Modal Nilai Riil Tertinggi) untuk Pilihan 2 Jaring Pengaman Peluang Tinggi (≥ 90%). Dilengkapi studi kasus nyata siswa.
          </p>
        </div>

        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-1.5">
          <span class="font-black text-slate-900 uppercase tracking-wider text-[11px] block">BAB II &bull; Metodologi Pembobotan Murni Akademik (100% Adil &amp; Terstandar)</span>
          <p class="text-slate-600 leading-relaxed">
            Menjelaskan formula <strong>Rapor 50% &amp; TKA 50%</strong> (Mapel Pendukung 35% + Rata-rata 15%), pembobotan antar-mapel 60%-40% (total 100%), serta rasionalisasi pelepasan sertifikat lomba (menghilangkan zero-value bagi mayoritas siswa) dan pemurnian fungsi kualitatif kuis Holland RIASEC.
          </p>
        </div>

        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-1.5">
          <span class="font-black text-slate-900 uppercase tracking-wider text-[11px] block">BAB III &bull; Master Pemetaan 27 Program Studi &amp; Mapel Pendukung Resmi</span>
          <p class="text-slate-600 leading-relaxed">
            Tabel komprehensif 27 Program Studi favorit PTN klaster 1 mencakup 7 Rumpun Keilmuan (Teknologi, Teknik Rekayasa, Kedokteran, Sains MIPA, Bisnis, Sosial Hukum, Seni Desain) disinkronkan dengan <strong>Kepmendikbudristek No. 345/M/2022</strong> dan SNPMB BPPP Kemdikbud.
          </p>
        </div>

        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-1.5">
          <span class="font-black text-slate-900 uppercase tracking-wider text-[11px] block">BAB IV &bull; Alur Kerja Sistem Digital &amp; SOP Konseling Guru BK</span>
          <p class="text-slate-600 leading-relaxed">
            Integrasi 5 Tahapan Siswa dalam aplikasi, panduan verifikasi Dasbor Guru BK, pengisian catatan bimbingan, persetujuan roadmap karier, dan pencetakan lembar rekapitulasi resmi berkop sekolah.
          </p>
        </div>

        <div class="p-4 rounded-2xl bg-slate-50 border border-slate-200/80 space-y-1.5">
          <span class="font-black text-slate-900 uppercase tracking-wider text-[11px] block">BAB V &bull; Lembar Pengesahan Dokumen Resmi</span>
          <p class="text-slate-600 leading-relaxed">
            Halaman pengesahan tanda tangan Koordinator Tim Bimbingan Konseling dan Koordinator Pengembang Sistem Informasi Karier SMAN 3 Jakarta.
          </p>
        </div>
      </div>
    </div>

    <!-- Footer -->
    <footer class="text-center text-xs text-slate-400 py-4">
      &copy; 2026 SMA Negeri 3 Jakarta Teladan &bull; Unit Bimbingan dan Konseling &bull; Dokumen Rahasia &amp; Terakreditasi
    </footer>

  </div>

  <!-- Script Instant Base64 Downloader -->
  <script>
    const DOCX_BASE64 = "{b64_data}";

    function downloadDocxBase64() {{
      try {{
        const byteCharacters = atob(DOCX_BASE64);
        const byteNumbers = new Array(byteCharacters.length);
        for (let i = 0; i < byteCharacters.length; i++) {{
          byteNumbers[i] = byteCharacters.charCodeAt(i);
        }}
        const byteArray = new Uint8Array(byteNumbers);
        const blob = new Blob([byteArray], {{
          type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        }});
        
        const link = document.createElement("a");
        link.href = URL.createObjectURL(blob);
        link.download = "LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx";
        document.body.appendChild(link);
        link.click();
        document.body.removeChild(link);
        URL.revokeObjectURL(link.href);
      }} catch (err) {{
        console.error("Gagal mendownload via base64, mengalihkan ke link server:", err);
        window.location.href = "http://127.0.0.1:8000/download-laporan-lengkap/";
      }}
    }}
  </script>
</body>
</html>
'''

output_path = r"C:\Users\reali\Videos\Captures\SQL\sma 3\DOWNLOAD_DOKUMEN_BK_SMAN3.html"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"✅ Halaman Portal Download Berhasil Dibuat: {output_path}")

