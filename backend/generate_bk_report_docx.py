# -*- coding: utf-8 -*-
"""
Script untuk membuat dokumen Word (.docx) resmi:
Laporan Penjelasan Sistem Pembobotan & Strategi Rekomendasi Program Studi SNBP
Khusus Tim Bimbingan dan Konseling (BK) SMA Negeri 3 Jakarta
Format: Hitam Putih (Monokromatik Formal), Bahasa Edukatif & Bimbingan Konseling
"""

import os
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

def build_bk_report(file_path):
    doc = Document()
    
    # 1. Page Margins (Normal 1 inch)
    sections = doc.sections
    for s in sections:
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
    
    # Header KOP Dokumen Resmi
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
    
    r_sub = p_kop.add_run("UNIT BIMBINGAN DAN KONSELING (BK) & TIM LAYANAN KARIER KELAS XII\nJl. Setiabudi II No. 1, Setiabudi, Jakarta Selatan 12910 | Telp: (021) 5255144\n")
    r_sub.font.size = Pt(8.5)
    r_sub.font.color.rgb = RGBColor(50, 50, 50)
    
    # Double line divider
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
    r_t1 = p_title.add_run("LAPORAN RESMI LAYANAN BIMBINGAN KARIER")
    r_t1.font.size = Pt(14)
    r_t1.font.bold = True
    r_t1.font.color.rgb = RGBColor(0, 0, 0)
    
    p_subtitle = doc.add_paragraph()
    p_subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_subtitle.paragraph_format.space_after = Pt(14)
    r_subt = p_subtitle.add_run("MEKANISME DUA JALUR REKOMENDASI PROGRAM STUDI & STRUKTUR PEMBOBOTAN AKADEMIK\nDALAM RANGKA PERSIAPAN SELEKSI NASIONAL BERDASARKAN PRESTASI (SNBP) TAHUN 2026")
    r_subt.font.size = Pt(10.5)
    r_subt.font.bold = True
    r_subt.font.color.rgb = RGBColor(0, 0, 0)

    # Identitas Dokumen Table
    info_table = doc.add_table(rows=4, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_table.autofit = False
    info_table.columns[0].width = Inches(2.2)
    info_table.columns[1].width = Inches(4.3)
    
    infos = [
        ("Peruntukan Dokumen", ": Seluruh Guru Bimbingan dan Konseling (BK) Kelas XII"),
        ("Tujuan Sistem", ": Panduan Teknis Konseling Penentuan Pilihan 1 & 2 SNBP Siswa"),
        ("Prinsip Utama", ": Objektif, Berkeadilan (Bebas Bias Lomba), & Strategis (Aspiratif vs Realistis)"),
        ("Tahun Ajaran / Sasaran", ": 2025/2026 — Siswa Eligible & Peminatan Perguruan Tinggi"),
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
    # 1. PENDAHULUAN & LATAR BELAKANG UNTUK GURU BK
    # -------------------------------------------------------------------------
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    r_h1 = h1.add_run("1. LATAR BELAKANG & TUJUAN UNTUK GURU BIMBINGAN KONSELING")
    r_h1.font.size = Pt(12)
    r_h1.font.bold = True
    r_h1.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Bimbingan dan Konseling (BK) di tingkat SMA memiliki peran krusial dalam mengawal masa transisi siswa menuju "
        "jenjang pendidikan tinggi. Dalam proses pemilihan program studi pada jalur Seleksi Nasional Berdasarkan Prestasi (SNBP), "
        "Guru BK kerap menghadapi tantangan klasik yang sangat manusiawi dari siswa dan orang tua siswa, antara lain:\n"
        "1. Kesenjangan antara Impian dan Realitas: Siswa memiliki cita-cita pada prodi tertentu (misalnya Kedokteran atau Teknik Informatika), "
        "namun nilai rapor pada mata pelajaran pendukungnya belum berada pada level aman persaingan nasional.\n"
        "2. Dilema Konseling Guru BK: Memaksa siswa mengubah jurusan impian berisiko mematikan motivasi belajar siswa; "
        "sebaliknya, membiarkan siswa memilih prodi impian tanpa perhitungan matang berisiko besar menyebabkan kegagalan total di SNBP.\n"
        "3. Ketiadaan Sertifikat Kejuaraan pada Mayoritas Siswa: Lebih dari 75% siswa yang berprestasi akademik di kelas tidak memiliki piagam "
        "kejuaraan tingkat nasional (Puspresnas), sehingga memerlukan alat ukur yang adil dan tidak mendiskriminasi siswa tanpa sertifikat lomba."
    )
    
    add_callout(
        doc,
        "Fokus Pembaruan Sistem Digital BK SMAN 3 Jakarta:",
        [
            "Sistem ini dirancang bukan untuk menggantikan peran Guru BK, melainkan sebagai 'Alat Bantu Navigasi Cerdas' "
            "yang menyediakan data objektif dua sudut pandang sekaligus: (1) Menghargai Aspirasi Minat Siswa, dan (2) Memberikan Jaring Pengaman Realistis.",
            "Dengan dua perspektif ini, Guru BK dapat membimbing siswa menyusun kombinasi strategi resmi: Pilihan 1 untuk Jurusan Impian, "
            "dan Pilihan 2 untuk Jurusan Berpeluang Lolos Tertinggi (Jaring Pengaman)."
        ]
    )

    # -------------------------------------------------------------------------
    # 2. DUA JALUR REKOMENDASI (DUAL TRACK) DALAM SISTEM
    # -------------------------------------------------------------------------
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    r_h2 = h2.add_run("2. MEKANISME DUA JALUR REKOMENDASI: ASPIRATIF VS REALISTIS")
    r_h2.font.size = Pt(12)
    r_h2.font.bold = True
    r_h2.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Sistem menerapkan pendekatan Dual-Track yang memisahkan secara jelas dua jalur perhitungan rekomendasi "
        "agar Guru BK dapat memberikan konseling komprehensif:"
    )
    
    # Table 2 Jalur
    track_table = doc.add_table(rows=5, cols=3)
    track_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    track_table.autofit = False
    track_table.columns[0].width = Inches(1.8)
    track_table.columns[1].width = Inches(2.4)
    track_table.columns[2].width = Inches(2.3)
    
    headers = ["Parameter Perbandingan", "Jalur 1: Aspiratif (Minat Awal)", "Jalur 2: Realistis (Modal Riil)"]
    hdr_row = track_table.rows[0]
    for i, h_text in enumerate(headers):
        set_cell_background(hdr_row.cells[i], "EFEFEF")
        p_hdr = hdr_row.cells[i].paragraphs[0]
        p_hdr.paragraph_format.space_before = Pt(3)
        p_hdr.paragraph_format.space_after = Pt(3)
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_hdr.add_run(h_text)
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    track_data = [
        ("Titik Tolak Penilaian", "Berdasarkan Minat Awal yang dipilih siswa di sistem (Cth: Minat Sains Kimia).", "Agnostik Minat: Sistem murni memindai nilai tertinggi absolut siswa tanpa bias minat."),
        ("Fokus Mata Pelajaran", "Sistem mengunci mapel yang linier dengan minat (Cth: Kimia & Matematika).", "Sistem mengambil 2 mapel rapor & TKA tertinggi siswa (Cth: B. Indonesia & TIK)."),
        ("Peruntukan di Seleksi", "Ditetapkan sebagai REKOMENDASI PILIHAN 1 (Prodi Impian / Aspiratif).", "Ditetapkan sebagai REKOMENDASI PILIHAN 2 (Jaring Pengaman / Peluang Maksimal)."),
        ("Manfaat bagi Guru BK", "Mengetahui kesiapan akademik siswa mengejar impiannya dan memetakan gap belajar.", "Memberikan kepastian jaring pengaman agar siswa tidak gugur tanpa cadangan lolos."),
    ]
    
    for row_idx, row_vals in enumerate(track_data):
        row = track_table.rows[row_idx + 1]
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
            
    set_table_borders(track_table, color="000000", sz="6")
    
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Contoh Kasus Nyata Siswa
    p_ex_title = doc.add_paragraph()
    p_ex_title.paragraph_format.space_before = Pt(6)
    p_ex_title.paragraph_format.space_after = Pt(2)
    r_ex = p_ex_title.add_run("Contoh Kasus Nyata dalam Bimbingan Konseling:")
    r_ex.font.size = Pt(10.5)
    r_ex.font.bold = True
    r_ex.font.color.rgb = RGBColor(0, 0, 0)
    
    add_callout(
        doc,
        "Ilustrasi Kasus Siswa (Raditya Pratama):",
        [
            "• Minat Awal Siswa: Memilih bidang 'Teknologi & Komputasi' dengan cita-cita 'Software Engineer'.",
            "• Hasil Jalur 1 (Aspiratif): Sistem langsung memeriksa nilai Matematika dan TIK (Rapor & TKA). "
            "Sistem merekomendasikan 'Teknik Informatika' dengan persentase kesiapan 100% pada Pilihan 1.",
            "• Hasil Jalur 2 (Realistis): Sistem juga melihat modal nilai riil tertinggi siswa secara keseluruhan "
            "(TIK: 94.8 dan Matematika: 88.0). Sistem mencocokkannya dengan prodi berdaya tampung aman dan menghasilkan "
            "'Sistem & Teknologi Informasi' (Indeks Peluang Lolos: 98%) sebagai Pilihan 2.",
            "• Rekomendasi Guru BK: Pasang 'Teknik Informatika' di Pilihan 1 dan 'Sistem Informasi' di Pilihan 2. "
            "Strategi ini membuat siswa merasa aspirasinya dihargai, sekaligus terlindungi oleh jaring pengaman peluang tinggi."
        ]
    )

    # -------------------------------------------------------------------------
    # 3. STRUKTUR PEMBOBOTAN MURNI AKADEMIK (RAPOR 50% & TKA 50%)
    # -------------------------------------------------------------------------
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    r_h3 = h3.add_run("3. STRUKTUR PEMBOBOTAN MURNI AKADEMIK (100% BEBAS BIAS LOMBA)")
    r_h3.font.size = Pt(12)
    r_h3.font.bold = True
    r_h3.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Berdasarkan evaluasi terhadap kondisi nyata siswa kelas XII SMAN 3 Jakarta, sistem kini menggunakan "
        "rumusan pembobotan murni akademik yang terbagi secara proporsional seimbang antara rekam jejak sekolah (Rapor) "
        "dan uji standarisasi akademik sekolah (TKA):"
    )
    
    # Table Bobot Murni Akademik
    bobot_table = doc.add_table(rows=6, cols=4)
    bobot_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bobot_table.autofit = False
    bobot_table.columns[0].width = Inches(1.8)
    bobot_table.columns[1].width = Inches(1.8)
    bobot_table.columns[2].width = Inches(1.1)
    bobot_table.columns[3].width = Inches(1.8)
    
    b_headers = ["Pilar Penilaian", "Komponen Kriteria", "Bobot", "Tujuan & Fungsi Edukatif"]
    b_hdr_row = bobot_table.rows[0]
    for i, h_text in enumerate(b_headers):
        set_cell_background(b_hdr_row.cells[i], "EFEFEF")
        p_hdr = b_hdr_row.cells[i].paragraphs[0]
        p_hdr.paragraph_format.space_before = Pt(3)
        p_hdr.paragraph_format.space_after = Pt(3)
        p_hdr.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p_hdr.add_run(h_text)
        run.font.size = Pt(9.5)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0, 0, 0)
        
    b_data = [
        ("PILAR RAPOR (50%)\nRekam Jejak Smt 1–5", "Mapel Pendukung Prodi (2 Mapel)", "35%", "Mengukur kesiapan akademis pada mata pelajaran kunci prodi (Kepmendikbud 345/M/2022)."),
        ("PILAR RAPOR (50%)\nRekam Jejak Smt 1–5", "Rata-Rata Seluruh Mapel (Umum)", "15%", "Memenuhi syarat sah Komponen 1 SNBP (Rata-rata seluruh mapel minimal 50%)."),
        ("PILAR TKA (50%)\nStandarisasi SMAN 3", "Subtes TKA Relevan Prodi", "35%", "Menilai kemampuan nalar pada uji terstandar sekolah yang linier dengan rumpun prodi."),
        ("PILAR TKA (50%)\nStandarisasi SMAN 3", "Rata-Rata Skor TKA Total", "15%", "Tolok ukur konsistensi daya nalar kuantitatif & literasi siswa secara menyeluruh."),
        ("TOTAL AKUMULASI", "Semua Kriteria Murni Akademik", "100%", "Kombinasi Adil, Terukur, dan Menghilangkan Distorsi Tanpa Sertifikat Lomba."),
    ]
    
    for row_idx, row_vals in enumerate(b_data):
        row = bobot_table.rows[row_idx + 1]
        is_total = (row_idx == len(b_data) - 1)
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
            
    set_table_borders(bobot_table, color="000000", sz="6")
    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # Penjelasan Pembobotan Antar Mapel 100%
    p_mapel_title = doc.add_paragraph()
    p_mapel_title.paragraph_format.space_before = Pt(6)
    p_mapel_title.paragraph_format.space_after = Pt(2)
    r_mp = p_mapel_title.add_run("Aturan Pembobotan Antar-Mata Pelajaran (Total = 100%):")
    r_mp.font.size = Pt(10.5)
    r_mp.font.bold = True
    r_mp.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Ketika mengevaluasi dua mata pelajaran pendukung pada masing-masing prodi (baik di Jalur Minat maupun Jalur Realistis), "
        "sistem membagi bobot secara proporsional tuntas 100%:\n"
        "• Mata Pelajaran Utama (Kunci 1): Bobot 60% — Mata pelajaran paling fundamental untuk prodi tersebut (contoh: Biologi untuk Kedokteran, Matematika untuk Informatika, Fisika untuk Teknik Mesin).\n"
        "• Mata Pelajaran Pendukung (Kunci 2): Bobot 40% — Mata pelajaran komplementer wajib (contoh: Kimia untuk Kedokteran, TIK untuk Informatika, Matematika untuk Teknik Mesin).\n"
        "Dengan cara ini, total bobot per-mapel selalu berjumlah tepat 100% sebelum digabungkan ke pilar rapor dan TKA."
    )

    # Penjelasan Mengapa Sertifikat Lomba & RIASEC Dilepas dari Rumus Peluang
    h3_sub = doc.add_paragraph()
    h3_sub.paragraph_format.space_before = Pt(10)
    h3_sub.paragraph_format.space_after = Pt(2)
    r_sub_title = h3_sub.add_run("Mengapa Sertifikat Lomba dan RIASEC Dilepas dari Angka Persentase Kelolosan?")
    r_sub_title.font.size = Pt(10.5)
    r_sub_title.font.bold = True
    r_sub_title.font.color.rgb = RGBColor(0, 0, 0)

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "1. Keadilan bagi Seluruh Siswa (Eliminasi Zero-Value):\n"
        "Pada sistem lama, siswa tanpa sertifikat lomba langsung mendapat nilai 0 pada kriteria prestasi. "
        "Hal ini sangat merugikan siswa rajin yang fokus pada nilai rapor dan belajar namun tidak pernah mengikuti lomba tingkat kota/nasional. "
        "Dengan sistem baru, 100% siswa memiliki nilai rapor lengkap dan nilai TKA sekolah, sehingga kompetisi internal berjalan adil dan objektif.\n\n"
        "2. Menempatkan RIASEC pada Fungsi Sejatinya:\n"
        "Kuesioner minat Holland (RIASEC) di Tahap 2 tetap dijalankan oleh siswa, namun fungsinya kini dimurnikan sebagai "
        "'Instrumen Bimbingan Kualitatif'. Skor RIASEC membantu Guru BK memahami tipe kepribadian siswa dan mendiskusikan rencana karier "
        "jangka panjang (Career Roadmap 4 Tahun), namun tidak lagi mengurangi atau mendongkrak skor persentase matematis kelolosan prodi."
    )

    # -------------------------------------------------------------------------
    # 4. LANDASAN KEBIJAKAN & REGULASI RESMI
    # -------------------------------------------------------------------------
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(4)
    r_h4 = h4.add_run("4. LANDASAN HUKUM & KEBIJAKAN SELEKSI NASIONAL")
    r_h4.font.size = Pt(12)
    r_h4.font.bold = True
    r_h4.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Seluruh perancangan kriteria dan pemetaan mata pelajaran di sistem bimbingan karier SMAN 3 Jakarta "
        "sepenuhnya mengacu pada payung hukum resmi Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi:\n"
        "1. Permendikbudristek No. 48 Tahun 2022:\n"
        "   - Komponen 1 (Pasal 5 Ayat 1): Rata-rata nilai rapor seluruh mata pelajaran paling sedikit 50%.\n"
        "   - Komponen 2 (Pasal 5 Ayat 2): Nilai rapor paling banyak 2 mata pelajaran pendukung program studi yang dituju, portofolio, dan/atau prestasi.\n"
        "2. Kepmendikbudristek No. 345/M/2022 tentang Mata Pelajaran Pendukung Program Studi dalam SNBP:\n"
        "   - Tabel acuan resmi nasional yang mengikat seluruh PTN di Indonesia untuk menetapkan mata pelajaran relevan pada Kurikulum Merdeka dan Kurikulum 2013.\n"
        "3. Standar Kebijakan Pengujian Akademik Terstandar SMAN 3 Jakarta:\n"
        "   - Pelaksanaan Tes Kemampuan Akademik (TKA) berkala sebagai instrumen kalibrasi sekolah guna mengukur daya saing riil siswa menghadapi seleksi SNBP dan UTBK-SNBT nasional."
    )

    # -------------------------------------------------------------------------
    # 5. PANDUAN KERJA PRAKTIS BAGI GURU BK
    # -------------------------------------------------------------------------
    h5 = doc.add_paragraph()
    h5.paragraph_format.space_before = Pt(14)
    h5.paragraph_format.space_after = Pt(4)
    r_h5 = h5.add_run("5. PANDUAN KERJA PRAKTIS GURU BK DALAM MENGGUNAKAN SISTEM")
    r_h5.font.size = Pt(12)
    r_h5.font.bold = True
    r_h5.font.color.rgb = RGBColor(0, 0, 0)
    
    add_callout(
        doc,
        "Langkah-Langkah Praktis Bimbingan Individual Guru BK:",
        [
            "1. Meninjau Dasbor BK: Guru BK dapat membuka profil siswa untuk melihat rekam jejak nilai rapor 5 semester, "
            "grafik tren konsistensi belajar, serta skor TKA terstandar.",
            "2. Membandingkan Pilihan 1 vs Pilihan 2: Buka tab 'Formulasi Pilihan PTN'. Cermati apakah prodi aspiratif (Pilihan 1) "
            "dan prodi realistis (Pilihan 2) sudah saling melengkapi. Jika siswa memilih dua prodi yang sama-sama sangat ketat (kategori high-risk), "
            "Guru BK dapat mengarahkan agar Pilihan 2 diubah menjadi prodi dari Jalur Realistis yang berindeks kelolosan di atas 90%.",
            "3. Memanfaatkan Hasil RIASEC: Gunakan profil RIASEC (misal IRE, SEC) pada sesi tatap muka untuk membahas apakah kepribadian "
            "siswa cocok dengan lingkungan kerja masa depan di jurusan tersebut.",
            "4. Mengisi Catatan Konseling & Validasi: Tuliskan rekomendasi resmi guru BK pada form catatan konseling. "
            "Catatan ini otomatis muncul pada lembar Rekapitulasi Cetak PDF resmi yang dibawa siswa kepada orang tua.",
            "5. Cetak Berkas Rekapitulasi: Cetak lembar PDF sebagai bukti portofolio konseling resmi sekolah yang siap ditandatangani "
            "oleh Guru BK, Siswa, dan Orang Tua."
        ]
    )

    # -------------------------------------------------------------------------
    # 6. LEMBAR PENGESAHAN DOKUMEN
    # -------------------------------------------------------------------------
    h6 = doc.add_paragraph()
    h6.paragraph_format.space_before = Pt(18)
    h6.paragraph_format.space_after = Pt(6)
    r_h6 = h6.add_run("6. LEMBAR PENGESAHAN & PENUTUP")
    r_h6.font.size = Pt(12)
    r_h6.font.bold = True
    r_h6.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(14)
    p.add_run(
        "Demikian laporan penjelasan sistem pembobotan akademik dan mekanisme dua jalur rekomendasi program studi ini disusun. "
        "Diharapkan dokumen ini menjadi pedoman bersama bagi seluruh Guru Bimbingan dan Konseling di lingkungan SMA Negeri 3 Jakarta "
        "dalam memberikan layanan prima demi mengantarkan peserta didik Teladan menembus perguruan tinggi negeri impian."
    )
    
    # Signatures Table
    sig_table = doc.add_table(rows=3, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_table.autofit = False
    sig_table.columns[0].width = Inches(3.2)
    sig_table.columns[1].width = Inches(3.3)
    
    # Row 0: Date & Place
    r0_c0 = sig_table.rows[0].cells[0].paragraphs[0]
    r0_c0.paragraph_format.space_after = Pt(4)
    r0_c0.add_run("Mengetahui,\nKoordinator Tim Bimbingan dan Konseling\nSMA Negeri 3 Jakarta").font.size = Pt(9.5)
    
    r0_c1 = sig_table.rows[0].cells[1].paragraphs[0]
    r0_c1.paragraph_format.space_after = Pt(4)
    r0_c1.add_run("Jakarta, 9 November 2026\nTim Pengembang Sistem Bimbingan Karier\nSMA Negeri 3 Jakarta").font.size = Pt(9.5)
    
    # Row 1: Space for Signature
    sig_table.rows[1].cells[0].paragraphs[0].paragraph_format.space_before = Pt(40)
    sig_table.rows[1].cells[1].paragraphs[0].paragraph_format.space_before = Pt(40)
    
    # Row 2: Names & NIP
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
    
    # Remove all borders from signature table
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

    # Save to path
    doc.save(file_path)
    print(f"✅ Dokumen berhasil dibuat: {file_path}")

if __name__ == '__main__':
    target_paths = [
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\backend\static\docs\Laporan_Pembobotan_dan_Rekomendasi_Prodi_Untuk_Guru_BK.docx",
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\Laporan_Pembobotan_dan_Rekomendasi_Prodi_Untuk_Guru_BK.docx",
        r"C:\Users\reali\.gemini\antigravity\brain\7edf5c2b-ba6a-4908-91e3-c527007d427c\Laporan_Pembobotan_dan_Rekomendasi_Prodi_Untuk_Guru_BK.docx"
    ]
    for p in target_paths:
        os.makedirs(os.path.dirname(p), exist_ok=True)
        build_bk_report(p)

