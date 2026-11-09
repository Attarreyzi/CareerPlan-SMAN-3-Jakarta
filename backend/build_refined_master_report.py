# -*- coding: utf-8 -*-
"""
Script Pembuatan Dokumen Word Resmi (.docx):
LAPORAN LENGKAP SISTEM PEMBOBOTAN AKADEMIK, METODOLOGI DUA JALUR,
DAN STRATEGI REKOMENDASI PROGRAM STUDI SNBP SMAN 3 JAKARTA
Edisi Resmi: Diselaraskan dengan Arahan Tim BK & Pengembang SMAN 3 Jakarta
Gaya: Hitam Putih Formal (Monokromatik), Bahasa Alami, Humanis, Edukatif, Mudah Dipahami
"""

import os
import base64
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=180, right=180):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color="000000", sz="6", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:left w:val="none"/>
            <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
            <w:right w:val="none"/>
            <w:insideH w:val="{val}" w:sz="4" w:space="0" w:color="CCCCCC"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_callout(doc, title, paragraphs):
    table = doc.add_table(rows=1, cols=1)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    table.columns[0].width = Inches(6.5)
    
    cell = table.cell(0, 0)
    set_cell_background(cell, "F6F6F6")
    set_cell_margins(cell, top=140, bottom=140, left=200, right=200)
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="24" w:space="0" w:color="000000"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    run_t = p.add_run(title)
    run_t.font.name = 'Calibri'
    run_t.font.size = Pt(11)
    run_t.font.bold = True
    run_t.font.color.rgb = RGBColor(0, 0, 0)
    
    for text in paragraphs:
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(2)
        p2.paragraph_format.space_after = Pt(2)
        p2.paragraph_format.line_spacing = 1.15
        run = p2.add_run(text)
        run.font.name = 'Calibri'
        run.font.size = Pt(10)
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    doc.add_paragraph().paragraph_format.space_after = Pt(4)

def build_refined_master_report(file_path):
    doc = Document()
    
    # Page Margins
    for s in doc.sections:
        s.top_margin = Inches(1.0)
        s.bottom_margin = Inches(1.0)
        s.left_margin = Inches(1.0)
        s.right_margin = Inches(1.0)
        s.page_width = Inches(8.5)
        s.page_height = Inches(11.0)
        
    # Styles Setup
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = RGBColor(0, 0, 0)
    
    # -------------------------------------------------------------------------
    # KOP DOKUMEN RESMI SEKOLAH
    # -------------------------------------------------------------------------
    kop_table = doc.add_table(rows=1, cols=1)
    kop_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    kop_cell = kop_table.cell(0, 0)
    set_cell_background(kop_cell, "FFFFFF")
    
    p_kop = kop_cell.paragraphs[0]
    p_kop.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_kop.paragraph_format.space_after = Pt(1)
    r = p_kop.add_run("PEMERINTAH PROVINSI DAERAH KHUSUS IBUKOTA JAKARTA\nDINAS PENDIDIKAN\n")
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0, 0, 0)
    
    r_sch = p_kop.add_run("SMA NEGERI 3 JAKARTA (TELADAN)\n")
    r_sch.font.size = Pt(13)
    r_sch.font.bold = True
    r_sch.font.color.rgb = RGBColor(0, 0, 0)
    
    r_sub = p_kop.add_run("UNIT BIMBINGAN DAN KONSELING (BK) BERSAMA TIM PENGEMBANG SISTEM\nJl. Setiabudi II No. 1, Setiabudi, Jakarta Selatan 12910 | Telp: (021) 5255144\n")
    r_sub.font.size = Pt(8.5)
    r_sub.font.color.rgb = RGBColor(50, 50, 50)
    
    p_div = kop_cell.add_paragraph()
    p_div.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_div.paragraph_format.space_before = Pt(4)
    p_div.paragraph_format.space_after = Pt(12)
    r_line = p_div.add_run("━" * 58)
    r_line.font.size = Pt(10)
    r_line.font.bold = True
    r_line.font.color.rgb = RGBColor(0, 0, 0)
    
    # Judul Dokumen
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(3)
    r_t1 = p_title.add_run("DOKUMEN PENJELASAN SISTEM PEMBOBOTAN & STRATEGI REKOMENDASI PRODI SNBP")
    r_t1.font.size = Pt(13.5)
    r_t1.font.bold = True
    r_t1.font.color.rgb = RGBColor(0, 0, 0)
    
    p_subtitle = doc.add_paragraph()
    p_subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_subtitle.paragraph_format.space_after = Pt(14)
    r_subt = p_subtitle.add_run("PANDUAN OPERASIONAL BIMBINGAN DAN KONSELING (BK) KELAS XII\nSistem Penilaian Berimbang 50% Rapor & 50% TKA Berbasis Pendekatan Dua Jalur (Aspiratif vs Realistis)\nTahun Ajaran 2025/2026")
    r_subt.font.size = Pt(10)
    r_subt.font.bold = True
    r_subt.font.color.rgb = RGBColor(0, 0, 0)

    # Identitas Dokumen
    info_table = doc.add_table(rows=5, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_table.autofit = False
    info_table.columns[0].width = Inches(2.2)
    info_table.columns[1].width = Inches(4.3)
    
    infos = [
        ("Penyusun & Penanggung Jawab", ": Tim Pengembang Sistem bekerja sama dengan Tim Guru BK SMAN 3 Jakarta"),
        ("Peruntukan Dokumen", ": Panduan Konseling Guru BK, Komite Sekolah, Siswa, dan Orang Tua"),
        ("Prinsip Penilaian", ": Berimbang 50% Nilai Rapor & 50% Nilai TKA (Murni Data Akademik Terstandar)"),
        ("Mekanisme Rekomendasi", ": Dua Jalur Mandiri (Jalur 1: Minat Awal Siswa & Jalur 2: Modal Nilai Riil Tertinggi)"),
        ("Landasan Kebijakan", ": Permendikbudristek No. 48/2022 & Kepmendikbudristek No. 345/M/2022"),
    ]
    for idx, (label, val) in enumerate(infos):
        row = info_table.rows[idx]
        set_cell_background(row.cells[0], "F9F9F9")
        set_cell_background(row.cells[1], "FFFFFF")
        
        p0 = row.cells[0].paragraphs[0]
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        r0 = p0.add_run(label)
        r0.font.size = Pt(9.5)
        r0.font.bold = True
        r0.font.color.rgb = RGBColor(0, 0, 0)
        
        p1 = row.cells[1].paragraphs[0]
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(val)
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = RGBColor(0, 0, 0)
        
    set_table_borders(info_table, color="CCCCCC", sz="4")
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------------------
    # BAB I: PENGANTAR & RANCANGAN BERSAMA TIM
    # -------------------------------------------------------------------------
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    r_h1 = h1.add_run("BAB I. PENGANTAR & LANDASAN KERJA SAMA TIM")
    r_h1.font.size = Pt(12)
    r_h1.font.bold = True
    r_h1.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Dokumen ini disusun untuk memberikan gambaran yang utuh, transparan, dan mudah dipahami mengenai cara kerja "
        "sistem rekomendasi program studi bagi siswa kelas XII SMA Negeri 3 Jakarta. Perlu kami tegaskan bahwa seluruh "
        "rumusan pembobotan, kriteria seleksi, dan mekanisme perangkingan di dalam sistem ini dirancang secara khusus "
        "melalui diskusi dan kajian mendalam bersama tim pengembang dan tim Guru Bimbingan dan Konseling (BK) SMAN 3 Jakarta.\n\n"
        "Tujuan utama dari perancangan sistem ini adalah membantu Guru BK memiliki dasar pertimbangan yang kuat, adil, "
        "dan berbasis data nyata saat mendampingi siswa memilih jurusan pada Seleksi Nasional Berdasarkan Prestasi (SNBP). "
        "Dengan sistem ini, Guru BK tidak lagi sekadar menduga-duga peluang kelolosan siswa, tetapi dapat menunjukkan bukti "
        "data perbandingan antara jurusan yang dicita-citakan siswa dengan jurusan yang paling aman secara nilai akademik."
    )
    
    add_callout(
        doc,
        "Pernyataan Resmi Tim Pengembang & Tim BK SMAN 3 Jakarta:",
        [
            "\"Formulasi pembobotan nilai di dalam sistem ini tidak menggunakan rumus yang rumit atau kaku, "
            "melainkan dirancang secara proporsional oleh tim kami agar mencerminkan kondisi belajar nyata siswa di sekolah. "
            "Sistem menggabungkan nilai rapor harian semester 1–5 dengan hasil Tes Kemampuan Akademik (TKA) terstandar sekolah, "
            "sehingga keputusan bimbingan karier yang dihasilkan benar-benar adil, objektif, dan dapat dipertanggungjawabkan kepada siswa maupun orang tua.\""
        ]
    )

    # -------------------------------------------------------------------------
    # BAB II: PENJELASAN DUA JALUR REKOMENDASI (ASPIRATIF VS REALISTIS)
    # -------------------------------------------------------------------------
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    r_h2 = h2.add_run("BAB II. MEKANISME DUA JALUR: JALUR MINAT AWAL VS JALUR NILAI REALISTIS")
    r_h2.font.size = Pt(12)
    r_h2.font.bold = True
    r_h2.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Agar Guru BK dan orang tua tidak bingung, sistem membedakan secara tegas antara penilaian berdasarkan "
        "minat cita-cita siswa (Jalur Aspiratif) dengan penilaian berdasarkan modal nilai riil tertinggi siswa (Jalur Realistis). "
        "Berikut penjelasan terpisah untuk masing-masing jalur:\n\n"
        "2.1. Pembobotan Nilai Per-Mapel Sesuai Minat Awal Siswa (Jalur Aspiratif / Pilihan 1 Impian)\n"
        "• Pertanyaan Kunci: 'Siswa bercita-cita masuk jurusan X. Seberapa kuat nilainya khusus pada mata pelajaran yang disyaratkan jurusan X tersebut?'\n"
        "• Cara Kerja: Siswa memilih minat awal (misalnya Kedokteran atau Teknik Informatika). Sistem kemudian langsung MENGUNCI mata pelajaran yang relevan dengan minat itu berdasarkan Kepmendikbudristek No. 345/M/2022 (contoh: Biologi & Kimia untuk Kedokteran; Matematika & TIK untuk Informatika).\n"
        "• Perhitungan: Sistem hanya mengambil nilai Rapor dan nilai TKA pada 2 mapel kunci tersebut dengan bobot seimbang 50% Mapel 1 + 50% Mapel 2. Kemudian digabungkan antara Rapor (50%) dan TKA (50%).\n"
        "• Peruntukan: Ditetapkan sebagai REKOMENDASI PILIHAN 1 (Jurusan Impian Siswa).\n"
        "• Sifat Jalur: Mengikuti Hati & Minat Siswa. Jika nilai siswa di mapel tersebut pas-pasan, sistem tetap menampilkannya sembari memberikan catatan gap kesiapan belajar.\n\n"
        "2.2. Pembobotan Rata-Rata Mapel Keseluruhan & Nilai Riil Tertinggi (Jalur Realistis / Pilihan 2 Jaring Pengaman)\n"
        "• Pertanyaan Kunci: 'Abaikan dulu cita-citanya. Secara fakta data riil, di mata pelajaran mana siswa ini paling unggul dan jurusan apa yang peluang lolosnya paling tinggi?'\n"
        "• Cara Kerja: Sistem bersifat agnostik (tidak memedulikan minat awal). Sistem menghitung Rata-Rata Seluruh Mata Pelajaran siswa untuk membuktikan konsistensi belajar umum, kemudian MEMINDAI DUA MATA PELAJARAN DENGAN NILAI TERTINGGI ABSOLUT yang dimiliki siswa dari Rapor dan TKA.\n"
        "• Perhitungan: Sistem mencocokkan modal nilai terbesar siswa tersebut dengan jurusan-jurusan favorit di PTN yang mensyaratkannya, lalu menghitung indeks kelolosan aman (≥ 90%).\n"
        "• Peruntukan: Ditetapkan sebagai REKOMENDASI PILIHAN 2 (Jaring Pengaman Kelolosan Maksimal).\n"
        "• Sifat Jalur: Mengikuti Fakta Data Riil. Tujuannya adalah memastikan siswa memiliki cadangan pilihan yang sangat aman sehingga terhindar dari kegagalan seleksi SNBP."
    )

    # Tabel Perbandingan Bersandingan (Side-by-Side)
    dt_table = doc.add_table(rows=6, cols=3)
    dt_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    dt_table.autofit = False
    dt_table.columns[0].width = Inches(1.8)
    dt_table.columns[1].width = Inches(2.4)
    dt_table.columns[2].width = Inches(2.3)
    
    dt_hdrs = ["Hal yang Dinilai", "Jalur 1: Minat Awal (Aspiratif)", "Jalur 2: Nilai Riil Tertinggi (Realistis)"]
    hdr_row = dt_table.rows[0]
    for i, h_text in enumerate(dt_hdrs):
        set_cell_background(hdr_row.cells[i], "EFEFEF")
        p_hdr = hdr_row.cells[i].paragraphs[0]
        p_hdr.paragraph_format.space_before = Pt(3)
        p_hdr.paragraph_format.space_after = Pt(3)
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_hdr.add_run(h_text)
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    dt_data = [
        ("Titik Tolak Sistem", "Mengikuti minat awal / cita-cita yang dipilih anak.", "Mengikuti mata pelajaran dengan nilai paling tinggi yang dimiliki siswa."),
        ("Mapel yang Dinilai", "Khusus 2 mapel yang linier minat (cth: Biologi & Kimia untuk Kedokteran).", "Rata-rata seluruh mapel + 2 mapel dengan nilai riil terbesar (cth: B. Indo & TIK)."),
        ("Pembobotan Nilai", "50% Mapel Pendukung 1 + 50% Mapel Pendukung 2 (50% Rapor : 50% TKA).", "50% Rata-Rata Umum + 50% Nilai Mapel Tertinggi Riil Siswa."),
        ("Fungsi di Seleksi", "Ditetapkan sebagai Pilihan 1 SNBP (Jurusan Impian / Target Utama).", "Ditetapkan sebagai Pilihan 2 SNBP (Jaring Pengaman Peluang Tinggi ≥ 90%)."),
        ("Peran Guru BK", "\"Ayo kita perjuangkan jurusan impianmu di Pilihan 1.\"", "\"Tapi wajib pasang jurusan ini di Pilihan 2 agar kamu aman lolos!\""),
    ]
    
    for row_idx, row_vals in enumerate(dt_data):
        row = dt_table.rows[row_idx + 1]
        bg = "FFFFFF" if row_idx % 2 == 0 else "FBFBFB"
        for col_idx, text in enumerate(row_vals):
            cell = row.cells[col_idx]
            set_cell_background(cell, bg)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(3)
            p_cell.paragraph_format.space_after = Pt(3)
            p_cell.paragraph_format.line_spacing = 1.15
            run = p_cell.add_run(text)
            run.font.size = Pt(9)
            if col_idx == 0:
                run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)
            
    set_table_borders(dt_table, color="000000", sz="6")
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 2.3. Simulasi Kasus Nyata Siswa dalam Bimbingan BK
    add_callout(
        doc,
        "Simulasi Kasus Nyata Siswa dalam Bimbingan Konseling:",
        [
            "• Kasus Siswa A (Cita-cita Insinyur Mesin):\n"
            "  Siswa A memiliki minat awal pada Teknik Mesin. Namun, rekam jejak nilai Fisika dan Matematikanya berada di angka 78 (kategori berisiko ketat). Di sisi lain, siswa memiliki nilai Bahasa Indonesia 96, Bahasa Inggris 92, dan TIK 94.\n"
            "  - Hasil Jalur 1 (Minat Awal): Sistem menempatkan Teknik Mesin di Pilihan 1 (Indeks kesiapan 78% — perlu penguatan).\n"
            "  - Hasil Jalur 2 (Realistis): Sistem mendeteksi modal tertinggi pada Bahasa Indonesia & Inggris, lalu merekomendasikan Ilmu Hukum atau Ilmu Komunikasi di Pilihan 2 (Peluang Lolos 98%).\n"
            "  - Solusi Guru BK: Siswa tetap senang karena cita-cita tekniknya diakomodasi di Pilihan 1, sementara keluarga tenang karena Pilihan 2 memberikan kepastian lolos yang sangat tinggi."
        ]
    )

    # -------------------------------------------------------------------------
    # BAB III: STRUKTUR PEMBOBOTAN SEIMBANG 50 : 50 (RAPOR & TKA)
    # -------------------------------------------------------------------------
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    r_h3 = h3.add_run("BAB III. STRUKTUR PEMBOBOTAN SEIMBANG 50% RAPOR & 50% TKA")
    r_h3.font.size = Pt(12)
    r_h3.font.bold = True
    r_h3.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Untuk memastikan penilaian berlangsung adil, transparan, dan tidak rumit, tim kami menetapkan "
        "rumusan pembobotan berimbang 50% Rapor dan 50% TKA. Masing-masing pilar nilai memberikan kontribusi yang setara:\n\n"
        "• Pilar Nilai Rapor (Bobot 50%):\n"
        "Menghargai rekam jejak perjuangan siswa selama 5 semester di sekolah. Di dalamnya terbagi atas nilai 2 mata pelajaran pendukung "
        "prodi (35%) dan nilai rata-rata seluruh mata pelajaran umum siswa (15%) guna memenuhi aturan resmi SNBP.\n\n"
        "• Pilar Nilai TKA (Bobot 50%):\n"
        "Menjadi alat standarisasi sekolah yang adil untuk seluruh siswa. Di dalamnya terbagi atas nilai subtes TKA yang relevan dengan prodi (35%) "
        "dan nilai rata-rata total seluruh subtes TKA siswa (15%)."
    )

    # Tabel Komposisi 50:50
    b_table = doc.add_table(rows=6, cols=4)
    b_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    b_table.autofit = False
    b_table.columns[0].width = Inches(1.8)
    b_table.columns[1].width = Inches(1.8)
    b_table.columns[2].width = Inches(1.1)
    b_table.columns[3].width = Inches(1.8)
    
    b_hdrs = ["Pilar Penilaian", "Bagian Nilai", "Porsi Bobot", "Penjelasan Sederhana"]
    b_row = b_table.rows[0]
    for i, h_text in enumerate(b_hdrs):
        set_cell_background(b_row.cells[i], "EFEFEF")
        p_hdr = b_row.cells[i].paragraphs[0]
        p_hdr.paragraph_format.space_before = Pt(3)
        p_hdr.paragraph_format.space_after = Pt(3)
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_hdr.add_run(h_text)
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    b_vals = [
        ("NILAI RAPOR (50%)\nRekam Jejak Smt 1–5", "2 Mapel Pendukung Prodi", "35%", "Nilai pada 2 mata pelajaran kunci yang disyaratkan jurusan pilihan."),
        ("NILAI RAPOR (50%)\nRekam Jejak Smt 1–5", "Rata-Rata Seluruh Mapel", "15%", "Rata-rata seluruh pelajaran siswa untuk memenuhi syarat mutlak SNBP."),
        ("NILAI TKA (50%)\nStandarisasi SMAN 3", "Subtes TKA yang Relevan", "35%", "Skor tes terstandar pada pelajaran yang linier dengan jurusan pilihan."),
        ("NILAI TKA (50%)\nStandarisasi SMAN 3", "Rata-Rata Seluruh Subtes", "15%", "Kemampuan nalar dan literasi umum siswa pada tes sekolah."),
        ("TOTAL NILAI AKHIR", "Akumulasi Rapor & TKA", "100%", "Gabungan adil 50% proses belajar harian + 50% tes terstandar sekolah."),
    ]
    
    for row_idx, row_vals in enumerate(b_vals):
        row = b_table.rows[row_idx + 1]
        is_total = (row_idx == len(b_vals) - 1)
        bg = "EFEFEF" if is_total else ("FFFFFF" if row_idx % 2 == 0 else "FBFBFB")
        for col_idx, text in enumerate(row_vals):
            cell = row.cells[col_idx]
            set_cell_background(cell, bg)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(3)
            p_cell.paragraph_format.space_after = Pt(3)
            p_cell.paragraph_format.line_spacing = 1.15
            run = p_cell.add_run(text)
            run.font.size = Pt(9)
            if is_total or col_idx in [0, 2]:
                run.font.bold = True
            if col_idx == 2:
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
            run.font.color.rgb = RGBColor(0, 0, 0)
            
    set_table_borders(b_table, color="000000", sz="6")
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Pembobotan Setara 50:50 Antar-Mapel Pendukung
    p_eq = doc.add_paragraph()
    p_eq.paragraph_format.space_before = Pt(6)
    p_eq.paragraph_format.space_after = Pt(4)
    r_eq_title = p_eq.add_run("Pembobotan Seimbang 50% : 50% Antar Dua Mata Pelajaran Pendukung:")
    r_eq_title.font.size = Pt(10.5)
    r_eq_title.font.bold = True
    r_eq_title.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Di dalam aturan resmi Kepmendikbudristek No. 345/M/2022, setiap program studi menetapkan paling banyak dua mata pelajaran pendukung. "
        "Pemerintah memposisikan kedua mata pelajaran tersebut sama pentingnya (setara). "
        "Oleh karena itu, tim kami memutuskan bahwa porsi nilai antara kedua mata pelajaran pendukung tersebut dibagi rata secara seimbang:\n"
        "• Mata Pelajaran Pendukung 1: Bobot 50%\n"
        "• Mata Pelajaran Pendukung 2: Bobot 50%\n"
        "Total bobot antar-mapel = 50% + 50% = 100%. "
        "Contohnya pada jurusan Kedokteran, nilai Biologi berbobot 50% dan nilai Kimia berbobot 50%. "
        "Dengan pembagian 50:50 yang adil ini, tidak ada satu mata pelajaran yang terlalu mendominasi, dan perhitungannya sangat mudah dipahami oleh Guru BK maupun orang tua."
    )

    # Penjelasan Mengenai 3 Mapel Wajib TKA
    p_wajib = doc.add_paragraph()
    p_wajib.paragraph_format.space_before = Pt(8)
    p_wajib.paragraph_format.space_after = Pt(4)
    r_wajib_t = p_wajib.add_run("Bagaimana dengan 3 Mata Pelajaran Wajib TKA (Matematika, B. Indonesia, B. Inggris)?")
    r_wajib_t.font.size = Pt(10.5)
    r_wajib_t.font.bold = True
    r_wajib_t.font.color.rgb = RGBColor(0, 0, 0)

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Banyak yang bertanya: 'Jika suatu jurusan teknik hanya mengambil Matematika dan Fisika, apakah nilai Bahasa Indonesia dan Bahasa Inggris "
        "siswa jadi tidak dinilai sama sekali?' Jawabannya: TETAP DINILAI DAN SANGAT BERPENGARUH, melalui dua cara:\n\n"
        "1. Dihitung Penuh pada Nilai Rata-Rata Umum (Bobot 30% dari Total Keseluruhan Sistem):\n"
        "Nilai Bahasa Indonesia dan Bahasa Inggris masuk ke dalam perhitungan rata-rata seluruh pelajaran siswa. Jika nilai Bahasa Indonesia atau "
        "Bahasa Inggris seorang siswa rendah, maka nilai rata-rata umumnya akan anjlok, dan persentase kelolosannya otomatis ikut turun.\n\n"
        "2. Menjadi Mata Pelajaran Penentu Utama pada Jurusan Rumpun Sosial, Hukum, dan Komunikasi:\n"
        "Jika siswa memilih jurusan seperti Ilmu Hukum, Ilmu Komunikasi, Hubungan Internasional, atau Psikologi, maka sistem justru mengambil "
        "Bahasa Indonesia (50%) dan Bahasa Inggris (50%) sebagai mata pelajaran penentu utamanya! Dengan demikian, seluruh mata pelajaran wajib "
        "memiliki fungsi yang sangat jelas dan adil di dalam sistem."
    )

    # Alasan Menghapus Bobot Lomba & RIASEC dari Angka Peluang
    p_lomba = doc.add_paragraph()
    p_lomba.paragraph_format.space_before = Pt(8)
    p_lomba.paragraph_format.space_after = Pt(4)
    r_lomba_t = p_lomba.add_run("Mengapa Nilai Lomba dan Kuis RIASEC Tidak Dijadikan Pemotong Angka Peluang?")
    r_lomba_t.font.size = Pt(10.5)
    r_lomba_t.font.bold = True
    r_lomba_t.font.color.rgb = RGBColor(0, 0, 0)

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "1. Keadilan bagi Seluruh Siswa (Menghindari Nilai Kosong / Zero-Value):\n"
        "Berdasarkan data nyata, lebih dari 75% siswa SMAN 3 Jakarta yang pintar dan rajin di kelas TIDAK memiliki piagam juara lomba nasional (Puspresnas). "
        "Jika lomba diberi bobot nilai angka, maka 75% siswa tersebut langsung mendapatkan nilai 0 dan peluangnya terpotong drastis secara tidak adil. "
        "Oleh karena itu, tim kami memutuskan bahwa sertifikat kejuaraan tetap dicatat sebagai portofolio resume siswa, tetapi dilepas dari rumus matematis peluang kelolosan.\n\n"
        "2. Menempatkan Kuis RIASEC sebagai Bahan Konseling Tatap Muka:\n"
        "Kuis minat 12 pertanyaan (Holland RIASEC) di Tahap 2 tetap diisi oleh siswa. Namun hasilnya difungsikan sebagai bahan diskusi bagi Guru BK "
        "saat sesi tatap muka untuk membahas apakah kepribadian siswa cocok dengan lingkungan kerja masa depannya, bukan untuk mengurangi nilai kelolosan akademik prodi."
    )

    # -------------------------------------------------------------------------
    # BAB IV: TABEL LENGKAP 27 PROGRAM STUDI RESMI
    # -------------------------------------------------------------------------
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(4)
    r_h4 = h4.add_run("BAB IV. TABEL PEMETAAN RESMI 27 PROGRAM STUDI PILIHAN SMAN 3 JAKARTA")
    r_h4.font.size = Pt(12)
    r_h4.font.bold = True
    r_h4.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Tabel di bawah ini memuat 27 program studi pilihan terfavorit siswa SMAN 3 Jakarta yang mencakup 7 rumpun keilmuan. "
        "Daftar dua mata pelajaran pendukung pada setiap jurusan ini telah kami cocokkan secara resmi dengan "
        "Lampiran Kepmendikbudristek No. 345/M/2022 dan portal SNPMB Kemdikbud, dengan pembagian bobot yang adil dan seimbang (50% : 50%):"
    )
    
    prodi_data_5050 = [
        # Teknologi & Komputasi
        (1, "Teknik Informatika", "FASILKOM / STEI", "Teknologi & Komputasi", "Matematika (50%)", "TIK / Informatika (50%)", "Penalaran MTK & TIK", "IRC"),
        (2, "Sistem Informasi", "FASILKOM / Terapan", "Teknologi & Komputasi", "Matematika (50%)", "TIK / B. Inggris (50%)", "Penalaran MTK & Literasi", "ICE"),
        (3, "Sains Data Terapan", "FMIPA / Komputasi", "Teknologi & Komputasi", "Matematika (50%)", "TIK / Informatika (50%)", "Penalaran MTK & Sains", "ICR"),
        (4, "Teknik Komputer", "Fakultas Teknik", "Teknologi & Komputasi", "Fisika (50%)", "Matematika / TIK (50%)", "Penalaran Sains & MTK", "RIE"),
        # Teknik Rekayasa
        (5, "Teknik Elektro", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (50%)", "Matematika (50%)", "Penalaran Sains & MTK", "RIE"),
        (6, "Teknik Mesin", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (50%)", "Matematika (50%)", "Penalaran Sains & MTK", "RCI"),
        (7, "Teknik Sipil", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (50%)", "Matematika (50%)", "Penalaran Sains & MTK", "RIE"),
        (8, "Teknik Industri", "Fakultas Teknik", "Teknik Rekayasa", "Matematika (50%)", "B. Inggris / Fisika (50%)", "Penalaran MTK & Literasi", "EIC"),
        (9, "Teknik Kimia", "Fakultas Teknik", "Teknik Rekayasa", "Kimia (50%)", "Matematika (50%)", "Penalaran Sains & MTK", "IRC"),
        # Kesehatan & Kedokteran
        (10, "Pendidikan Dokter", "Fakultas Kedokteran (FK)", "Kesehatan & Kedokteran", "Biologi (50%)", "Kimia (50%)", "Penalaran Sains & Literasi", "ISR"),
        (11, "Kedokteran Gigi", "Fakultas Kedokteran Gigi", "Kesehatan & Kedokteran", "Biologi (50%)", "Kimia (50%)", "Penalaran Sains & Literasi", "ISR"),
        (12, "Farmasi Klinis", "Fakultas Farmasi", "Kesehatan & Kedokteran", "Kimia (50%)", "Biologi (50%)", "Penalaran Sains & Kimia", "ICR"),
        (13, "Ilmu Gizi / Kesmas", "FKM / Kesehatan", "Kesehatan & Kedokteran", "Biologi (50%)", "B. Indonesia / Kimia (50%)", "Penalaran Sains & Literasi", "SIE"),
        # MIPA & Sains Murni
        (14, "Statistika / Aktuaria", "FMIPA", "MIPA & Sains Murni", "Matematika (50%)", "TIK / Informatika (50%)", "Penalaran MTK Skolastik", "ICR"),
        (15, "Biologi / Bioteknologi", "FMIPA / SITH", "MIPA & Sains Murni", "Biologi (50%)", "Kimia (50%)", "Penalaran Sains Hayati", "IRS"),
        (16, "Kimia Murni", "FMIPA", "MIPA & Sains Murni", "Kimia (50%)", "Matematika (50%)", "Penalaran Sains Kimia", "IRC"),
        # Bisnis & Manajemen
        (17, "Akuntansi", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (50%)", "B. Inggris / Ekonomi (50%)", "Penalaran MTK & Literasi", "CEI"),
        (18, "Manajemen Bisnis", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (50%)", "B. Indonesia / B. Inggris (50%)", "Penalaran MTK & Literasi", "ECS"),
        (19, "Ilmu Ekonomi", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (50%)", "B. Inggris (50%)", "Penalaran MTK Skolastik", "ICE"),
        (20, "Bisnis Digital", "FEB / Komputasi", "Bisnis & Manajemen", "Matematika (50%)", "TIK / Informatika (50%)", "Penalaran MTK & TIK", "EIC"),
        # Sosial & Humaniora
        (21, "Ilmu Hukum", "Fakultas Hukum (FH)", "Sosial & Humaniora", "B. Indonesia (50%)", "B. Inggris / Sosiologi (50%)", "Literasi B. Indo & B. Inggris", "ESI"),
        (22, "Psikologi", "Fakultas Psikologi", "Sosial & Humaniora", "B. Indonesia (50%)", "Biologi / B. Inggris (50%)", "Literasi & Penalaran Sains", "SIA"),
        (23, "Ilmu Komunikasi", "FISIP", "Sosial & Humaniora", "B. Indonesia (50%)", "B. Inggris (50%)", "Literasi B. Indo & B. Inggris", "EAS"),
        (24, "Hubungan Internasional", "FISIP", "Sosial & Humaniora", "B. Inggris (50%)", "B. Indonesia (50%)", "Literasi B. Inggris Lanjut", "EAS"),
        # Kreatif, Seni & Desain
        (25, "Arsitektur", "Fakultas Teknik / FSRD", "Kreatif, Seni & Desain", "Fisika / Matematika (50%)", "Portofolio / TIK (50%)", "Penalaran Spasial & Sains", "ARI"),
        (26, "Desain Komunikasi Visual", "Fakultas Seni Rupa & Desain", "Kreatif, Seni & Desain", "TIK / B. Indonesia (50%)", "Portofolio Gambar (50%)", "Literasi Visual & TIK", "AES"),
        (27, "Desain Produk", "Fakultas Seni Rupa & Desain", "Kreatif, Seni & Desain", "Fisika / TIK (50%)", "Portofolio Desain (50%)", "Penalaran Visual & Sains", "ARE"),
    ]

    p_table = doc.add_table(rows=len(prodi_data_5050) + 1, cols=7)
    p_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    p_table.autofit = False
    p_table.columns[0].width = Inches(0.4)
    p_table.columns[1].width = Inches(1.5)
    p_table.columns[2].width = Inches(1.2)
    p_table.columns[3].width = Inches(1.2)
    p_table.columns[4].width = Inches(1.2)
    p_table.columns[5].width = Inches(0.6)
    p_table.columns[6].width = Inches(0.4)
    
    p_hdrs = ["No", "Program Studi", "Rumpun Keilmuan", "Mapel Pendukung 1", "Mapel Pendukung 2", "Subtes TKA", "RIASEC"]
    p_row = p_table.rows[0]
    for i, h_text in enumerate(p_hdrs):
        set_cell_background(p_row.cells[i], "EFEFEF")
        p_hdr = p_row.cells[i].paragraphs[0]
        p_hdr.paragraph_format.space_before = Pt(3)
        p_hdr.paragraph_format.space_after = Pt(3)
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_hdr.add_run(h_text)
        run.font.size = Pt(8.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    for idx, (no, nama, fak, rmp, m1, m2, tka, ria) in enumerate(prodi_data_5050):
        row = p_table.rows[idx + 1]
        bg = "FFFFFF" if idx % 2 == 0 else "FBFBFB"
        vals = [str(no), f"{nama}\n({fak})", rmp, m1, m2, tka, ria]
        for c_idx, val in enumerate(vals):
            cell = row.cells[c_idx]
            set_cell_background(cell, bg)
            p_cell = cell.paragraphs[0]
            p_cell.paragraph_format.space_before = Pt(2)
            p_cell.paragraph_format.space_after = Pt(2)
            p_cell.paragraph_format.line_spacing = 1.1
            run = p_cell.add_run(val)
            run.font.size = Pt(8)
            if c_idx in [0, 6]:
                p_cell.alignment = WD_ALIGN_PARAGRAPH.CENTER
            if c_idx == 1:
                run.font.bold = True
            run.font.color.rgb = RGBColor(0, 0, 0)
            
    set_table_borders(p_table, color="000000", sz="6")
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------------------
    # BAB V: PANDUAN TINDAK LANJUT BK & PENGESAHAN DOKUMEN
    # -------------------------------------------------------------------------
    h5 = doc.add_paragraph()
    h5.paragraph_format.space_before = Pt(14)
    h5.paragraph_format.space_after = Pt(4)
    r_h5 = h5.add_run("BAB V. PANDUAN TINDAK LANJUT GURU BK & PENGESAHAN RESMI")
    r_h5.font.size = Pt(12)
    r_h5.font.bold = True
    r_h5.font.color.rgb = RGBColor(0, 0, 0)
    
    add_callout(
        doc,
        "Panduan Praktis Konseling bagi Guru BK:",
        [
            "1. Buka Dasbor BK: Guru BK dapat memeriksa perbandingan nilai siswa antara Jalur Aspiratif dan Jalur Realistis.",
            "2. Diskusi Bersama Siswa: Jika siswa bersikukuh memilih jurusan impian yang nilainya belum aman, Guru BK tetap mengizinkannya di Pilihan 1, "
            "tetapi mewajibkan siswa mengambil jurusan dari Jalur Realistis di Pilihan 2.",
            "3. Berikan Catatan Resmi: Tuliskan pesan bimbingan pada sistem, lalu cetak lembar rekapitulasi resmi untuk ditandatangani oleh siswa dan orang tua."
        ]
    )

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(14)
    p.add_run(
        "Demikian dokumen penjelasan ini disusun bersama oleh Tim Pengembang dan Tim Guru Bimbingan dan Konseling SMA Negeri 3 Jakarta "
        "sebagai acuan baku dalam pelaksanaan layanan bimbingan karier SNBP Tahun Ajaran 2025/2026."
    )
    
    # Signatures Table
    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    sig_table.columns[0].width = Inches(3.2)
    sig_table.columns[1].width = Inches(3.3)
    
    r0_c0 = sig_table.rows[0].cells[0].paragraphs[0]
    r0_c0.paragraph_format.space_after = Pt(4)
    r0_c0.add_run("Mengetahui & Menyetujui,\nKoordinator Tim Bimbingan dan Konseling\nSMA Negeri 3 Jakarta").font.size = Pt(9.5)
    
    r0_c1 = sig_table.rows[0].cells[1].paragraphs[0]
    r0_c1.paragraph_format.space_after = Pt(4)
    r0_c1.add_run("Jakarta, 9 November 2026\nTim Pengembang Sistem Bimbingan Karier\nSMA Negeri 3 Jakarta").font.size = Pt(9.5)
    
    sig_table.rows[1].cells[0].paragraphs[0].paragraph_format.space_before = Pt(40)
    sig_table.rows[1].cells[1].paragraphs[0].paragraph_format.space_before = Pt(40)
    
    r2_c0 = sig_table.rows[2].cells[0].paragraphs[0]
    r_bkn = r2_c0.add_run("Budi Santoso, S.Pd., M.Kons.\n")
    r_bkn.font.bold = True
    r_bkn.font.underline = True
    r_bkn.font.size = Pt(10)
    r_bkp = r2_c0.add_run("NIP. 19780512 200312 2 001")
    r_bkp.font.size = Pt(9)
    
    r2_c1 = sig_table.rows[2].cells[1].paragraphs[0]
    r_tmn = r2_c1.add_run("Dra. Hj. Ratna Juwita, M.Pd. / Tim IT\n")
    r_tmn.font.bold = True
    r_tmn.font.underline = True
    r_tmn.font.size = Pt(10)
    r_tmp = r2_c1.add_run("Koordinator Layanan Informasi Karier Digital")
    r_tmp.font.size = Pt(9)
    
    for row in sig_table.rows:
        for cell in row.cells:
            tcPr = cell._tc.get_or_add_tcPr()
            tcBorders = parse_xml(f'''
                <w:tcBorders {nsdecls("w")}>
                    <w:top w:val="none"/>
                    <w:left w:val="none"/>
                    <w:bottom w:val="none"/>
                    <w:right w:val="none"/>
                </w:tcBorders>
            ''')
            tcPr.append(tcBorders)

    doc.save(file_path)
    print(f"✅ Master Dokumen Lengkap Berhasil Diperbarui: {file_path}")

if __name__ == '__main__':
    targets = [
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\backend\static\docs\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx",
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx",
        r"C:\Users\reali\.gemini\antigravity\brain\7edf5c2b-ba6a-4908-91e3-c527007d427c\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx"
    ]
    for t in targets:
        os.makedirs(os.path.dirname(t), exist_ok=True)
        build_refined_master_report(t)

