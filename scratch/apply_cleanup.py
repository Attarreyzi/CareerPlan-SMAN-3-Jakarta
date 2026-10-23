import re

def process_content(content):
    # 1. Remove "Ubah draf?" banner decision block in Tahap 4
    start_banner = '          <div class="p-5 bg-gradient-to-r from-teladan-navy to-[#18398a] text-white rounded-2xl flex flex-col md:flex-row items-center justify-between gap-4">'
    end_banner = '          <!-- Career Roadmap Draft -->'
    
    assert start_banner in content, "start_banner not found!"
    assert end_banner in content, "end_banner not found!"

    new_banner_t4 = """          <div class="p-5 bg-gradient-to-r from-teladan-navy to-[#18398a] text-white rounded-2xl flex flex-col md:flex-row items-center justify-between gap-4">
            <div>
              <div class="flex items-center space-x-2 text-xs font-semibold text-teladan-sky mb-1">
                <i class="fa-solid fa-graduation-cap"></i>
                <span>ALUR: PENYUSUNAN PETA JALAN KARIER (CAREER ROADMAP)</span>
              </div>
              <h3 class="text-xl font-extrabold">Peta Jalan Rencana Karier &amp; Studi Lanjut</h3>
              <p class="text-xs text-slate-200 mt-1">Draf target akademik dan persiapan studi lanjut disusun terstruktur berdasarkan program studi rekomendasi.</p>
            </div>
            <div class="flex items-center space-x-2">
              <span class="px-3.5 py-1.5 rounded-xl bg-white/10 text-slate-200 border border-white/20 font-bold text-xs flex items-center space-x-1.5">
                <i class="fa-solid fa-compass text-teladan-sky"></i>
                <span>Rencana Aksi 4 Tahun</span>
              </span>
            </div>
          </div>\n\n"""

    s_idx = content.find(start_banner)
    e_idx = content.find(end_banner, s_idx)
    content = content[:s_idx] + new_banner_t4 + content[e_idx:]

    # 2. Update Header Dokumen Rekapitulasi (remove static Diterbitkan 10 Oktober 2026)
    start_hdr = '            <!-- Header Dokumen -->'
    end_hdr = '            <!-- Bagian A: IDENTITAS SISWA -->'
    
    assert start_hdr in content, "start_hdr not found!"
    assert end_hdr in content, "end_hdr not found!"

    new_rekap_header = """            <!-- Header Dokumen -->
            <div class="border-b-2 border-slate-900 pb-4 flex flex-col sm:flex-row sm:items-center justify-between gap-4">
              <div>
                <div class="flex items-center space-x-2.5">
                  <div class="w-10 h-10 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-base shadow-xs print:w-8 print:h-8">
                    <i class="fa-solid fa-graduation-cap"></i>
                  </div>
                  <div>
                    <h3 class="text-xl sm:text-2xl font-black text-teladan-navy tracking-tight leading-tight">SMA NEGERI 3 JAKARTA</h3>
                    <p class="text-[11px] text-slate-500 font-semibold tracking-wide">Jalan Setiabudi II No. 1, Jakarta Selatan - Telp: (021) 5253818</p>
                  </div>
                </div>
                <h4 class="text-xs sm:text-sm font-black text-slate-900 tracking-wide mt-2 uppercase">Laporan Resmi Hasil Perencanaan Karier &amp; Rekomendasi Studi Lanjut</h4>
                <p class="text-[11px] text-slate-500">Layanan Bimbingan &amp; Konseling (BK) - Tahun Ajaran 2026/2027</p>
              </div>
              <div class="text-left sm:text-right sm:self-start flex flex-col items-start sm:items-end">
                <span class="px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 font-bold text-xs border border-emerald-200 print-hide">
                  Status: Terverifikasi Selesai
                </span>
                <span class="text-xs text-slate-600 font-bold mt-1 hidden print:block" id="printDocDateHeader">
                  Jakarta, 20 Oktober 2026
                </span>
              </div>
            </div>\n\n"""

    s_idx = content.find(start_hdr)
    e_idx = content.find(end_hdr, s_idx)
    content = content[:s_idx] + new_rekap_header + content[e_idx:]

    # 3. Add Lembar Pengesahan and Print-friendly buttons at bottom of Tahap 5
    start_btm = '            <!-- Tombol Aksi Bawah Dokumen -->'
    end_btm = '          </div>\n        </div>\n\n      </div>'
    
    assert start_btm in content, "start_btm not found!"
    assert end_btm in content, "end_btm not found!"

    new_rekap_bottom = """            <!-- Lembar Pengesahan Dokumen Resmi Cetak / PDF -->
            <div class="pt-6 border-t-2 border-slate-200 mt-6 grid grid-cols-2 gap-8 text-center text-xs no-break">
             
            </div>

            <!-- Tombol Aksi Bawah Dokumen (Sembunyi saat cetak) -->
            <div class="flex items-center justify-between pt-4 border-t border-slate-200 print-hide">
              <button type="button" onclick="jumpToSiswaStep(4)" class="px-5 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs transition">
                Kembali ke Draf Roadmap
              </button>
              <div class="flex items-center space-x-2">
                <button type="button" onclick="printOfficialPDFReport()" class="px-5 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs transition flex items-center space-x-1.5 shadow-2xs">
                  <i class="fa-solid fa-print"></i>
                  <span>Cetak / Download PDF</span>
                </button>
                <button type="button" onclick="finishFlowchartProcess()" class="px-6 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow transition flex items-center space-x-1.5">
                  <i class="fa-solid fa-circle-check"></i>
                  <span>Selesai (Kembali ke Beranda)</span>
                </button>
              </div>
            </div>\n"""

    s_idx = content.find(start_btm)
    e_idx = content.find(end_btm, s_idx)
    content = content[:s_idx] + new_rekap_bottom + content[e_idx:]

    # 4. Remove NISN from SVG
    old_svg_nisn = '<text x="50" y="190" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#334155">NISN : 0068492019</text>'
    new_svg_nisn = '<text x="50" y="190" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#334155">Sekolah : SMAN 3 Jakarta</text>'
    if old_svg_nisn in content:
        content = content.replace(old_svg_nisn, new_svg_nisn)

    # 5. Remove "Holland Code" label -> "Tipe RIASEC"
    content = re.sub(r'Orientasi Minat RIASEC \(Holland Code\)', 'Orientasi Asesmen Minat Kejuruan (Tipe RIASEC)', content)

    # 6. Replace AI text & robot icons in Tahap 3
    content = content.replace('<i class="fa-solid fa-robot text-base text-teladan-sky"></i>', '<i class="fa-solid fa-graduation-cap text-base text-teladan-sky"></i>')
    content = content.replace('<i class="fa-solid fa-robot"></i>', '<i class="fa-solid fa-user-tie"></i>')
    content = content.replace('<i class="fa-solid fa-robot text-teladan-sky"></i>', '<i class="fa-solid fa-user-tie text-teladan-sky"></i>')

    content = content.replace('Ruang Konsultasi Karier AI Teladan (RAG & SAW Grounded)', 'Pusat Konsultasi Karier &amp; Studi Lanjut (Layanan BK Teladan)')
    content = content.replace('Konselor AI Teladan:', 'Konselor BK Teladan:')
    content = content.replace('Konselor AI sedang menelusuri basis data RAG resmi & data SAW...', 'Konselor BK sedang memverifikasi basis data rujukan resmi & rapor...')
    content = content.replace('REKOMENDASI AI', 'HASIL REKOMENDASI SISTEM BK')
    content = content.replace('RAG Verified • PDDikti & SNPMB 2026', 'Rujukan Resmi - PDDikti & SNPMB 2026')
    content = content.replace('Draf Career Roadmap AI', 'Peta Jalan Rencana Karier 4 Tahun')

    # 7. Replace bullet points with dash
    content = content.replace('• <i>Software Engineer / Fullstack Developer</i>', '- <i>Software Engineer / Fullstack Developer</i>')
    content = content.replace('• <i>AI & Machine Learning Specialist</i>', '- <i>AI & Machine Learning Specialist</i>')
    content = content.replace('• <i>Cloud Infrastructure & DevOps Engineer</i>', '- <i>Cloud Infrastructure & DevOps Engineer</i>')
    content = content.replace('• <i>Cybersecurity Analyst & Security Architect</i>', '- <i>Cybersecurity Analyst & Security Architect</i>')
    content = content.replace('• <b>Teknik Informatika (Match 98%):</b>', '- <b>Teknik Informatika (Match 98%):</b>')
    content = content.replace('• <b>Sistem Informasi (Match 99%):</b>', '- <b>Sistem Informasi (Match 99%):</b>')
    content = content.replace('• Masa studi: 4 tahun Sarjana Kedokteran (S.Ked) + 2 tahun Program Profesi Dokter (Koas).', '- Masa studi: 4 tahun Sarjana Kedokteran (S.Ked) + 2 tahun Program Profesi Dokter (Koas).')
    content = content.replace('• Mapel Kunci SNBP: <b>Biologi</b> dan <b>Kimia</b>.', '- Mapel Kunci SNBP: <b>Biologi</b> dan <b>Kimia</b>.')
    content = content.replace('• Persyaratan khusus: Lulus tes kesehatan fisik dan tes buta warna total maupun parsial.', '- Persyaratan khusus: Lulus tes kesehatan fisik dan tes buta warna total maupun parsial.')

    # Replace generic bullet character • with -
    content = content.replace('&bull;', '-')
    content = content.replace('•', '-')

    # 8. Add printOfficialPDFReport function in JS
    print_function_js = """    // Fungsi Cetak Laporan PDF Resmi SMAN 3 Jakarta (Tanpa NISN & Tanggal Dinamis)
    function printOfficialPDFReport() {
      const today = new Date();
      const monthNames = [
        "Januari", "Februari", "Maret", "April", "Mei", "Juni",
        "Juli", "Agustus", "September", "Oktober", "November", "Desember"
      ];
      const day = today.getDate();
      const month = monthNames[today.getMonth()];
      const year = today.getFullYear();
      const formattedDate = `Jakarta, ${day} ${month} ${year}`;

      const ttdDateEl = document.getElementById('ttdTanggalDokumen');
     
      const printDocDateHeader = document.getElementById('printDocDateHeader');
      if (printDocDateHeader) {
        printDocDateHeader.textContent = formattedDate;
      }

      const sName = document.getElementById('studentInfoName')?.textContent || 'raditya pratama';
      const ttdSiswa = document.getElementById('ttdNamaSiswa');
      if (ttdSiswa) ttdSiswa.textContent = sName;

      // Panggil dialog cetak langsung
      window.print();
    }
"""

    if "function printOfficialPDFReport()" not in content:
        content = content.replace("    // Flowchart Selesai\n    function finishFlowchartProcess() {", print_function_js + "\n    // Flowchart Selesai\n    function finishFlowchartProcess() {")

    # 9. Add print CSS in <style>
    print_css = """
    /* ========================================================== */
    /* ATURAN CETAK RESMI PDF A4 (BERSIH, TERSTRUKTUR & RINGKAS)  */
    /* ========================================================== */
    @media print {
      @page {
        size: A4 portrait;
        margin: 10mm 14mm;
      }
      body {
        background: #ffffff !important;
        color: #0f172a !important;
        font-size: 9.5pt !important;
        line-height: 1.35 !important;
        -webkit-print-color-adjust: exact !important;
        print-color-adjust: exact !important;
      }
      /* Sembunyikan elemen web: nav, timeline, tombol aksi, modal */
      header, nav, footer,
      #stepProgressBadge,
      .grid.grid-cols-2.sm\\:grid-cols-3.lg\\:grid-cols-6,
      #toastNotification,
      .print-hide,
      button,
      #modalAddPrestasi, #modalAddOrganisasi, #modalLiveCamera, #modalPhotoPreview,
      #modalAktivasi, #modalBkNama, #modalBkKelas, #modalBkRapor, #modalBkProdi, #modalBkKarier, #modalBkRoadmap, #modalAddCustomMapel,
      #view-login, #view-bk,
      #siswaStep1, #siswaStep2, #siswaStep3, #siswaStep4, #siswaStep5 {
        display: none !important;
      }
      /* Tampilkan lembar rekapitulasi secara rapi */
      main {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
      }
      #view-siswa, #siswaStep6 {
        display: block !important;
        margin: 0 !important;
        padding: 0 !important;
        max-width: 100% !important;
        width: 100% !important;
        border: none !important;
        box-shadow: none !important;
      }
      .no-break {
        break-inside: avoid;
        page-break-inside: avoid;
      }
      .space-y-6 > * + * {
        margin-top: 0.85rem !important;
      }
      .space-y-4 > * + * {
        margin-top: 0.65rem !important;
      }
      .p-5, .p-6, .p-8 {
        padding: 0.65rem !important;
      }
    }
"""

    if "@media print" not in content:
        content = content.replace("</style>", print_css + "\n  </style>")

    return content

# Execute and apply to both files
def update_target_file(fname):
    with open(fname, 'r', encoding='utf-8') as f:
        c = f.read()
    new_c = process_content(c)
    with open(fname, 'w', encoding='utf-8') as f:
        f.write(new_c)
    print(f"PASS: Updated {fname} ({len(c)} -> {len(new_c)} bytes)")

update_target_file('career_planning_sman_3_jakarta.html')
update_target_file('backend/templates/index.html')
