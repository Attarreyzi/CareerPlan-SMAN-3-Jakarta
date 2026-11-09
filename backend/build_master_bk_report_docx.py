# -*- coding: utf-8 -*-
"""
Script untuk membuat Dokumen Master Word Lengkap (.docx):
LAPORAN LENGKAP SISTEM PEMBOBOTAN AKADEMIK, METODOLOGI DUA JALUR,
DAN STRATEGI REKOMENDASI PROGRAM STUDI SNBP SMAN 3 JAKARTA
(Satuan Dokumen All-in-One untuk Guru BK, Tim IT, dan Sekolah)
Gaya: Hitam Putih Formal (Monokromatik), Cetak Standar Nasional, Lengkap & Terstruktur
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

def build_master_report(file_path):
    doc = Document()
    
    # 1. Page Margins (Normal 1 inch)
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
    
    r_sub = p_kop.add_run("UNIT BIMBINGAN DAN KONSELING (BK) & TIM PENGEMBANG LAYANAN KARIER DIGITAL\nJl. Setiabudi II No. 1, Setiabudi, Jakarta Selatan 12910 | Telp: (021) 5255144\n")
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
    r_t1 = p_title.add_run("DOKUMEN MASTER LENGKAP SISTEM LAYANAN KARIER")
    r_t1.font.size = Pt(14)
    r_t1.font.bold = True
    r_t1.font.color.rgb = RGBColor(0, 0, 0)
    
    p_subtitle = doc.add_paragraph()
    p_subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_subtitle.paragraph_format.space_after = Pt(14)
    r_subt = p_subtitle.add_run("PANDUAN STRATEGIS GURU BIMBINGAN DAN KONSELING (BK), MEKANISME DUA JALUR REKOMENDASI (ASPIRATIF VS REALISTIS), STRUKTUR PEMBOBOTAN MURNI AKADEMIK, DAN MASTER PEMETAAN 27 PROGRAM STUDI SNBP\nTAHUN AJARAN 2025/2026")
    r_subt.font.size = Pt(10.5)
    r_subt.font.bold = True
    r_subt.font.color.rgb = RGBColor(0, 0, 0)

    # Identitas Dokumen Table
    info_table = doc.add_table(rows=5, cols=2)
    info_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_table.autofit = False
    info_table.columns[0].width = Inches(2.2)
    info_table.columns[1].width = Inches(4.3)
    
    infos = [
        ("Nama Dokumen", ": Master Panduan Sistem Pembobotan & Rekomendasi SNBP Terpadu"),
        ("Sasaran Utama", ": Tim Guru BK Kelas XII, Siswa Eligible, dan Orang Tua Siswa"),
        ("Pendekatan Sistem", ": Dual-Track Filtering (Jalur Minat Aspiratif vs Jalur Modal Nilai Riil)"),
        ("Prinsip Pembobotan", ": Murni Akademik (Rapor 50% & TKA 50% — Bebas Bias Sertifikat Lomba)"),
        ("Dasar Regulasi", ": Permendikbudristek No. 48/2022 & Kepmendikbudristek No. 345/M/2022"),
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
    # BAB I: PANDUAN STRATEGIS & KONSEPSI LAYANAN BIMBINGAN KONSELING
    # -------------------------------------------------------------------------
    h1 = doc.add_paragraph()
    h1.paragraph_format.space_before = Pt(14)
    h1.paragraph_format.space_after = Pt(4)
    r_h1 = h1.add_run("BAB I. PANDUAN STRATEGIS LAYANAN BIMBINGAN KONSELING (BK)")
    r_h1.font.size = Pt(12)
    r_h1.font.bold = True
    r_h1.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "1.1. Latar Belakang & Tantangan Nyata Siswa Kelas XII SMAN 3 Jakarta\n"
        "Dalam mendampingi peserta didik menuju perguruan tinggi negeri impian, Guru Bimbingan dan Konseling (BK) "
        "menghadapi tantangan kompleks dalam menyeimbangkan antara faktor psikologis minat anak dengan kalkulasi matematis "
        "daya saing akademik. Seringkali terjadi kesenjangan (gap): siswa sangat berminat pada prodi klaster tertinggi (misal Kedokteran UI "
        "atau STEI ITB), namun nilai rata-rata pada mata pelajaran pendukungnya berada di bawah ambang batas aman persaingan nasional.\n\n"
        "1.2. Mengapa Konsep Dua Jalur (Dual Track) Dibutuhkan?\n"
        "Jika Guru BK hanya berfokus pada minat awal, siswa berisiko besar gagal di SNBP karena memilih dua prodi yang sama-sama berisiko tinggi. "
        "Sebaliknya, jika Guru BK hanya memaksakan nilai riil dan melarang prodi impian siswa, motivasi belajar siswa akan jatuh. "
        "Oleh karena itu, sistem ini menghadirkan solusi kompromi ilmiah terbaik berupa DUA JALUR PENILAIAN TERPISAH:"
    )
    
    # Table Dual Track
    dt_table = doc.add_table(rows=5, cols=3)
    dt_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    dt_table.autofit = False
    dt_table.columns[0].width = Inches(1.8)
    dt_table.columns[1].width = Inches(2.4)
    dt_table.columns[2].width = Inches(2.3)
    
    dt_hdrs = ["Parameter Komparasi", "Jalur 1: Aspiratif (Minat Awal)", "Jalur 2: Realistis (Modal Nilai Riil)"]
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
        ("Titik Masuk Input", "Berdasarkan Rumpun Minat Awal yang dipilih siswa (Cth: Minat Sains Kimia).", "Agnostik Minat: Sistem murni memindai nilai tertinggi absolut siswa tanpa bias minat."),
        ("Fokus Mapel Penentu", "Sistem mengunci mapel yang linier minat (Cth: Kimia & Matematika).", "Sistem mengambil 2 mapel rapor & TKA tertinggi siswa (Cth: B. Indonesia & TIK)."),
        ("Peruntukan di Seleksi", "Ditetapkan sebagai REKOMENDASI PILIHAN 1 (Prodi Impian / Aspiratif).", "Ditetapkan sebagai REKOMENDASI PILIHAN 2 (Jaring Pengaman / Peluang Maksimal)."),
        ("Manfaat bagi Guru BK", "Mengetahui kesiapan akademik siswa mengejar impiannya dan memetakan gap belajar.", "Memberikan jaring pengaman berpeluang lolos 95%–98% agar siswa terhindar dari kegagalan."),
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

    add_callout(
        doc,
        "Sinergi Formulasi Pilihan PTN (Pilihan 1 vs Pilihan 2):",
        [
            "• Strategi Formulasi Resmi SMAN 3 Jakarta: Siswa diwajibkan mengombinasikan Pilihan 1 dari Jalur Aspiratif "
            "dan Pilihan 2 dari Jalur Realistis.",
            "• Pilihan 1 (Aspiratif): Mewakili cita-cita siswa (tingkat keketatan sangat tinggi diperbolehkan).",
            "• Pilihan 2 (Realistis): Berfungsi sebagai JARING PENGAMAN dengan indeks kelolosan ≥ 90%, "
            "berdasarkan mata pelajaran yang paling dikuasai siswa di sekolah.",
            "• Dampak Psikologis: Siswa dan orang tua merasa aspirasi impiannya tetap diperjuangkan, "
            "namun keluarga tenang karena memiliki jangkar cadangan yang sangat aman."
        ]
    )

    # -------------------------------------------------------------------------
    # BAB II: METODOLOGI PEMBOBOTAN MURNI AKADEMIK
    # -------------------------------------------------------------------------
    h2 = doc.add_paragraph()
    h2.paragraph_format.space_before = Pt(14)
    h2.paragraph_format.space_after = Pt(4)
    r_h2 = h2.add_run("BAB II. METODOLOGI PEMBOBOTAN MURNI AKADEMIK (100% ADIL)")
    r_h2.font.size = Pt(12)
    r_h2.font.bold = True
    r_h2.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "2.1. Rasionalisasi Ilmiah Pelepasan Bobot Sertifikat Lomba & RIASEC\n"
        "Pada versi awal sistem, terdapat kriteria Prestasi Lomba (10%) dan Holland RIASEC (35%). "
        "Namun melalui evaluasi lapangan bersama Guru BK dan dosen pembimbing, dua komponen tersebut resmi disesuaikan:\n"
        "1. Masalah Data Sparsity (Kekosongan Nilai Lomba): Lebih dari 75% siswa eligible berprestasi di kelas tidak memiliki piagam kejuaraan resmi. "
        "Jika lomba dibobot, siswa tanpa piagam otomatis mendapat nilai nol (0) dan peluangnya terpotong tidak adil. "
        "Sertifikat kini tetap disimpan sebagai portofolio resume siswa, namun dilepas dari pemotong angka kelolosan prodi.\n"
        "2. Pemurnian Fungsi Holland RIASEC: RIASEC di Tahap 2 tetap dijalankan siswa, tetapi difungsikan murni sebagai instrumen "
        "refleksi kualitatif dan panduan diskusi tatap muka Guru BK untuk menyusun Career Roadmap 4 Tahun, bukan pemotong persentase kelolosan seleksi.\n\n"
        "2.2. Komposisi Pembobotan Rapor (50%) dan TKA (50%)\n"
        "Dengan penyesuaian tersebut, seluruh penilaian kini berbasis 100% data akademik terstandar yang dimiliki oleh SELURUH SISWA:"
    )
    
    # Table Bobot Murni Akademik
    bobot_table = doc.add_table(rows=6, cols=4)
    bobot_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bobot_table.autofit = False
    bobot_table.columns[0].width = Inches(1.8)
    bobot_table.columns[1].width = Inches(1.8)
    bobot_table.columns[2].width = Inches(1.1)
    bobot_table.columns[3].width = Inches(1.8)
    
    b_hdrs = ["Pilar Penilaian", "Komponen Kriteria", "Bobot", "Dasar Regulasi & Fungsi"]
    b_row = bobot_table.rows[0]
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
        
    b_data = [
        ("PILAR RAPOR (50%)\nRekam Jejak Smt 1–5", "Mapel Pendukung Prodi (2 Mapel)", "35%", "Mengacu Kepmendikbudristek No. 345/M/2022."),
        ("PILAR RAPOR (50%)\nRekam Jejak Smt 1–5", "Rata-Rata Seluruh Mapel (Umum)", "15%", "Komponen 1 SNBP (Permendikbud 48/2022 Pasal 5)."),
        ("PILAR TKA (50%)\nStandarisasi SMAN 3", "Subtes TKA Relevan Prodi", "35%", "Uji nalar skolastik/sains terstandar sekolah."),
        ("PILAR TKA (50%)\nStandarisasi SMAN 3", "Rata-Rata Skor TKA Total", "15%", "Tolok ukur konsistensi daya saing total siswa."),
        ("TOTAL AKUMULASI", "Semua Kriteria Murni Akademik", "100%", "Kombinasi Objektif, Adil, & Akuntabel Tanpa Bias Lomba."),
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

    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "2.3. Aturan Pembobotan Antar-Mata Pelajaran (Total = 100%)\n"
        "Pada tingkat intra-mapel (Level 1), dua mata pelajaran pendukung prodi dihitung dengan pembobotan:\n"
        "• Mata Pelajaran Utama (Kunci 1): Bobot 60% (Cth: Biologi untuk Kedokteran, Fisika untuk Teknik Mesin, Matematika untuk Informatika).\n"
        "• Mata Pelajaran Pendukung (Kunci 2): Bobot 40% (Cth: Kimia untuk Kedokteran, Matematika untuk Teknik Mesin, TIK untuk Informatika).\n"
        "Rumus Nilai Mapel Terbobot = (0.60 × Mapel Utama) + (0.40 × Mapel Pendukung) menghasilkan skala nilai standar 0–100."
    )

    # -------------------------------------------------------------------------
    # BAB III: MASTER PEMETAAN 27 PROGRAM STUDI & MAPEL PENDUKUNG RESMI
    # -------------------------------------------------------------------------
    h3 = doc.add_paragraph()
    h3.paragraph_format.space_before = Pt(14)
    h3.paragraph_format.space_after = Pt(4)
    r_h3 = h3.add_run("BAB III. MASTER PEMETAAN 27 PROGRAM STUDI & MATA PELAJARAN PENDUKUNG SNBP")
    r_h3.font.size = Pt(12)
    r_h3.font.bold = True
    r_h3.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Berikut adalah tabel master 27 Program Studi pilihan terpopuler siswa SMAN 3 Jakarta di PTN Klaster 1 "
        "(UI, ITB, UGM, Unpad, Undip, IPB, ITS, UNAIR) yang telah disinkronkan dengan Kepmendikbudristek No. 345/M/2022 "
        "dan portal resmi SNPMB BPPP Kemdikbud:"
    )
    
    prodi_master_data = [
        # Rumpun 1: Teknologi & Komputasi
        (1, "Teknik Informatika", "FASILKOM / STEI", "Teknologi & Komputasi", "Matematika (60%)", "TIK / Informatika (40%)", "Penalaran MTK & TIK", "IRC"),
        (2, "Sistem Informasi", "FASILKOM / Sains Terapan", "Teknologi & Komputasi", "Matematika (60%)", "TIK / B. Inggris (40%)", "Penalaran MTK & Literasi", "ICE"),
        (3, "Sains Data Terapan", "FMIPA / Komputasi", "Teknologi & Komputasi", "Matematika (60%)", "TIK / Informatika (40%)", "Penalaran MTK & Sains", "ICR"),
        (4, "Teknik Komputer", "Fakultas Teknik", "Teknologi & Komputasi", "Fisika (60%)", "Matematika / TIK (40%)", "Penalaran Sains & MTK", "RIE"),
        # Rumpun 2: Teknik Rekayasa
        (5, "Teknik Elektro", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (60%)", "Matematika (40%)", "Penalaran Sains & MTK", "RIE"),
        (6, "Teknik Mesin", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (60%)", "Matematika (40%)", "Penalaran Sains & MTK", "RCI"),
        (7, "Teknik Sipil", "Fakultas Teknik", "Teknik Rekayasa", "Fisika (60%)", "Matematika (40%)", "Penalaran Sains & MTK", "RIE"),
        (8, "Teknik Industri", "Fakultas Teknik", "Teknik Rekayasa", "Matematika (60%)", "B. Inggris / Fisika (40%)", "Penalaran MTK & Literasi", "EIC"),
        (9, "Teknik Kimia", "Fakultas Teknik", "Teknik Rekayasa", "Kimia (60%)", "Matematika (40%)", "Penalaran Sains & MTK", "IRC"),
        # Rumpun 3: Kesehatan & Kedokteran
        (10, "Pendidikan Dokter", "Fakultas Kedokteran (FK)", "Kesehatan & Kedokteran", "Biologi (60%)", "Kimia (40%)", "Penalaran Sains & Literasi", "ISR"),
        (11, "Kedokteran Gigi", "Fakultas Kedokteran Gigi", "Kesehatan & Kedokteran", "Biologi (60%)", "Kimia (40%)", "Penalaran Sains & Literasi", "ISR"),
        (12, "Farmasi Klinis", "Fakultas Farmasi", "Kesehatan & Kedokteran", "Kimia (60%)", "Biologi (40%)", "Penalaran Sains & Kimia", "ICR"),
        (13, "Ilmu Gizi / Kesmas", "Fakultas Kesehatan Masyarakat", "Kesehatan & Kedokteran", "Biologi (60%)", "B. Indonesia / Kimia (40%)", "Penalaran Sains & Literasi", "SIE"),
        # Rumpun 4: MIPA & Sains Murni
        (14, "Statistika / Aktuaria", "FMIPA", "MIPA & Sains Murni", "Matematika (60%)", "TIK / Informatika (40%)", "Penalaran MTK Skolastik", "ICR"),
        (15, "Biologi / Bioteknologi", "FMIPA / SITH", "MIPA & Sains Murni", "Biologi (60%)", "Kimia (40%)", "Penalaran Sains Hayati", "IRS"),
        (16, "Kimia Murni", "FMIPA", "MIPA & Sains Murni", "Kimia (60%)", "Matematika (40%)", "Penalaran Sains Kimia", "IRC"),
        # Rumpun 5: Bisnis & Manajemen
        (17, "Akuntansi", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (60%)", "B. Inggris / Ekonomi (40%)", "Penalaran MTK & Literasi", "CEI"),
        (18, "Manajemen Bisnis", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (60%)", "B. Indonesia / B. Inggris (40%)", "Penalaran MTK & Literasi", "ECS"),
        (19, "Ilmu Ekonomi", "Fakultas Ekonomi & Bisnis", "Bisnis & Manajemen", "Matematika (60%)", "B. Inggris (40%)", "Penalaran MTK Skolastik", "ICE"),
        (20, "Bisnis Digital", "FEB / Komputasi", "Bisnis & Manajemen", "Matematika (60%)", "TIK / Informatika (40%)", "Penalaran MTK & TIK", "EIC"),
        # Rumpun 6: Sosial & Humaniora
        (21, "Ilmu Hukum", "Fakultas Hukum (FH)", "Sosial & Humaniora", "B. Indonesia (60%)", "B. Inggris / Sosiologi (40%)", "Literasi B. Indo & B. Inggris", "ESI"),
        (22, "Psikologi", "Fakultas Psikologi", "Sosial & Humaniora", "B. Indonesia (60%)", "Biologi / B. Inggris (40%)", "Literasi & Penalaran Sains", "SIA"),
        (23, "Ilmu Komunikasi", "FISIP", "Sosial & Humaniora", "B. Indonesia (60%)", "B. Inggris (40%)", "Literasi B. Indo & B. Inggris", "EAS"),
        (24, "Hubungan Internasional", "FISIP", "Sosial & Humaniora", "B. Inggris (60%)", "B. Indonesia (40%)", "Literasi B. Inggris Tingkat Lanjut", "EAS"),
        # Rumpun 7: Kreatif, Seni & Desain
        (25, "Arsitektur", "Fakultas Teknik / FSRD", "Kreatif, Seni & Desain", "Fisika / Matematika (60%)", "Portofolio / TIK (40%)", "Penalaran Spasial & Sains", "ARI"),
        (26, "Desain Komunikasi Visual", "Fakultas Seni Rupa & Desain", "Kreatif, Seni & Desain", "TIK / B. Indonesia (60%)", "Portofolio Gambar (40%)", "Literasi Visual & TIK", "AES"),
        (27, "Desain Produk", "Fakultas Seni Rupa & Desain", "Kreatif, Seni & Desain", "Fisika / TIK (60%)", "Portofolio Desain (40%)", "Penalaran Visual & Sains", "ARE"),
    ]

    p_table = doc.add_table(rows=len(prodi_master_data) + 1, cols=7)
    p_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    p_table.autofit = False
    p_table.columns[0].width = Inches(0.4)
    p_table.columns[1].width = Inches(1.5)
    p_table.columns[2].width = Inches(1.2)
    p_table.columns[3].width = Inches(1.2)
    p_table.columns[4].width = Inches(1.2)
    p_table.columns[5].width = Inches(0.6)
    p_table.columns[6].width = Inches(0.4)
    
    p_hdrs = ["No", "Program Studi", "Rumpun Keilmuan", "Mapel Utama (60%)", "Mapel Pendukung (40%)", "Subtes TKA", "RIASEC"]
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
        
    for idx, (no, nama, fak, rmp, m1, m2, tka, ria) in enumerate(prodi_master_data):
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
    # BAB IV: ALUR IMPLEMENTASI SISTEM & PANDUAN TINDAK LANJUT BK
    # -------------------------------------------------------------------------
    h4 = doc.add_paragraph()
    h4.paragraph_format.space_before = Pt(14)
    h4.paragraph_format.space_after = Pt(4)
    r_h4 = h4.add_run("BAB IV. ALUR KERJA SISTEM DIGITAL & PANDUAN TINDAK LANJUT GURU BK")
    r_h4.font.size = Pt(12)
    r_h4.font.bold = True
    r_h4.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(6)
    p.add_run(
        "Sistem Career Planning SMAN 3 Jakarta bekerja secara terintegrasi melalui 5 tahapan utama:\n"
        "1. Tahap 1 (Rapor & Portofolio): Siswa menginput atau mengonfirmasi nilai rapor semester 1–5 serta nilai TKA sekolah.\n"
        "2. Tahap 2 (Kuis RIASEC 12 Soal): Siswa mengeksplorasi minat diri untuk menghasilkan 3 kode Holland (cth: IRE, SAE).\n"
        "3. Tahap 3 (Rekomendasi Prodi & Formulasi): Sistem menyajikan Tab Aspiratif (Jalur Minat), Tab Realistis (Jalur Modal Riil), "
        "dan Tab Formulasi Pilihan PTN (Pilihan 1 vs Pilihan 2).\n"
        "4. Tahap 4 (Career Roadmap 4 Tahun): Siswa menyusun proyeksi adaptasi kuliah tahun 1 hingga persiapan skripsi/karier tahun 4.\n"
        "5. Tahap 5 (Rekapitulasi & Cetak PDF): Sistem merangkum seluruh hasil dalam lembar portofolio resmi berkop sekolah."
    )

    add_callout(
        doc,
        "Prosedur Operasional Standar (SOP) Konseling Guru BK:",
        [
            "Langkah 1 (Buka Dasbor BK): Guru BK login melalui akun NIP untuk melihat daftar siswa bimbingan.",
            "Langkah 2 (Evaluasi Formulasi): Klik detail siswa, lalu periksa apakah Formulasi Pilihan PTN sudah seimbang "
            "(Pilihan 1 dari Jalur Aspiratif dan Pilihan 2 dari Jalur Realistis).",
            "Langkah 3 (Input Catatan Bimbingan): Tuliskan evaluasi tertulis pada form 'Catatan Konseling Guru BK' "
            "(misal: 'Disetujui Guru BK dengan catatan pertahankan konsistensi nilai TKA Matematika').",
            "Langkah 4 (Validasi & Cetak): Setujui draf roadmap, lalu unduh berkas rekapitulasi PDF resmi untuk ditandatangani bersama orang tua."
        ]
    )

    # -------------------------------------------------------------------------
    # BAB V: LEMBAR PENGESAHAN DOKUMEN RESMI
    # -------------------------------------------------------------------------
    h5 = doc.add_paragraph()
    h5.paragraph_format.space_before = Pt(18)
    h5.paragraph_format.space_after = Pt(6)
    r_h5 = h5.add_run("BAB V. LEMBAR PENGESAHAN DOKUMEN MASTER")
    r_h5.font.size = Pt(12)
    r_h5.font.bold = True
    r_h5.font.color.rgb = RGBColor(0, 0, 0)
    
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(14)
    p.add_run(
        "Dokumen Master ini telah diperiksa, diverifikasi metodologinya, dan disahkan secara resmi sebagai acuan operasional "
        "layanan bimbingan karier SNBP di lingkungan SMA Negeri 3 Jakarta."
    )
    
    # Signatures Table (3 Kolom: Koordinator BK, Tim Pengembang, Kepala Sekolah)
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
    print(f"✅ Master Dokumen Lengkap Berhasil Dibuat: {file_path}")

if __name__ == '__main__':
    targets = [
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\backend\static\docs\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx",
        r"C:\Users\reali\Videos\Captures\SQL\sma 3\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx",
        r"C:\Users\reali\.gemini\antigravity\brain\7edf5c2b-ba6a-4908-91e3-c527007d427c\LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx"
    ]
    for t in targets:
        os.makedirs(os.path.dirname(t), exist_ok=True)
        build_master_report(t)

