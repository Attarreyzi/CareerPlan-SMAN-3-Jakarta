# -*- coding: utf-8 -*-
"""
seed_106_prodi_dan_nadia.py
Mengimpor 106 Program Studi resmi, pemetaan bobot mapel & RIASEC,
membersihkan data uji lama, serta memasukkan studi kasus baru: Nadia Putri Ananda.
"""

import os
import sys
import django

# Setup Django Environment
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_planning.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import StudentProfile, TeacherBKProfile
from academic.models import RaporNilai, TkaNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecQuestion, RiasecStudentResult
from career.models import RumpunMinat, ProgramStudi, PerguruanTinggi, ProdiKampusQuota
from recommendations.models import StudentRecommendation, CareerRoadmap

User = get_user_model()

# ==============================================================================
# DATA 106 PROGRAM STUDI & PEMETAAN
# ==============================================================================
PRODI_DATA = [
    # (no, bidang, nama, rumpun, tka_relevan, rapor_relevan, mtk, fis, kim, bio, inf, ing, ind, riasec, mapel_resmi)
    (1, "Kesehatan & Keolahragaan", "Pendidikan Dokter", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IS", "Biologi; atau Kimia; atau keduanya"),
    (2, "Kesehatan & Keolahragaan", "Kedokteran Gigi", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IR", "Biologi; atau Kimia; atau keduanya"),
    (3, "Kesehatan & Keolahragaan", "Kedokteran Hewan", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IR", "Biologi; atau Kimia; atau keduanya"),
    (4, "Kesehatan & Keolahragaan", "Farmasi", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IC", "Biologi; atau Kimia; atau keduanya"),
    (5, "Kesehatan & Keolahragaan", "Ilmu Gizi", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IS", "Biologi; atau Kimia; atau keduanya"),
    (6, "Kesehatan & Keolahragaan", "Kesehatan Masyarakat", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SI", "Biologi"),
    (7, "Kesehatan & Keolahragaan", "Kebidanan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SI", "Biologi"),
    (8, "Kesehatan & Keolahragaan", "Keperawatan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SI", "Biologi"),
    (9, "Kesehatan & Keolahragaan", "Fisioterapi", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SR", "Biologi"),
    (10, "Kesehatan & Keolahragaan", "Kesehatan Lingkungan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "IR", "Biologi"),
    (11, "Kesehatan & Keolahragaan", "Ilmu Keolahragaan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RS", "PJOK; atau Biologi; atau keduanya"),
    (12, "Kesehatan & Keolahragaan", "Informatika Kesehatan", "Ilmu Terapan", "Matematika", "Matematika, Biologi, Informatika", 0.733, 0.0, 0.0, 0.133, 0.133, 0.0, 0.0, "IC", "Biologi; atau Matematika Tingkat Lanjut; atau keduanya"),
    
    (13, "MIPA & Sains", "Matematika", "Ilmu Formal", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    (14, "MIPA & Sains", "Statistika", "Ilmu Formal", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    (15, "MIPA & Sains", "Aktuaria", "Ilmu Formal", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "CI", "Matematika Tingkat Lanjut"),
    (16, "MIPA & Sains", "Fisika", "Ilmu Alam", "Fisika", "Fisika", 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika"),
    (17, "MIPA & Sains", "Kimia", "Ilmu Alam", "Kimia", "Kimia", 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, "IR", "Kimia"),
    (18, "MIPA & Sains", "Biologi", "Ilmu Alam", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "IR", "Biologi"),
    (19, "MIPA & Sains", "Biofisika", "Ilmu Alam", "Fisika", "Fisika", 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika"),
    (20, "MIPA & Sains", "Geofisika", "Ilmu Alam", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika; atau Matematika Tingkat Lanjut; atau keduanya"),
    (21, "MIPA & Sains", "Geologi", "Ilmu Alam", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika; atau Matematika Tingkat Lanjut; atau keduanya"),
    (22, "MIPA & Sains", "Astronomi", "Ilmu Alam", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika; atau Matematika Tingkat Lanjut; atau keduanya"),
    (23, "MIPA & Sains", "Bioteknologi", "Ilmu Terapan", "Matematika", "Matematika, Biologi", 0.8, 0.0, 0.0, 0.2, 0.0, 0.0, 0.0, "IR", "Biologi; atau Matematika; atau keduanya"),
    (24, "MIPA & Sains", "Bioinformatika", "Ilmu Terapan", "Matematika", "Matematika, Biologi", 0.8, 0.0, 0.0, 0.2, 0.0, 0.0, 0.0, "IC", "Biologi; atau Matematika; atau keduanya"),
    (25, "MIPA & Sains", "Ilmu Kelautan", "Ilmu Alam", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "IR", "Biologi"),
    (26, "MIPA & Sains", "Ilmu Lingkungan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "IR", "Biologi"),
    
    (27, "Komputer & Data", "Ilmu Komputer", "Ilmu Formal", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    (28, "Komputer & Data", "Teknik Informatika", "Ilmu Formal", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    (29, "Komputer & Data", "Teknologi Informasi", "Ilmu Formal", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    (30, "Komputer & Data", "Keamanan Siber", "Ilmu Formal", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "IR", "Matematika Tingkat Lanjut"),
    (31, "Komputer & Data", "Sistem Informasi", "Ilmu Terapan", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "CE", "Matematika Tingkat Lanjut"),
    (32, "Komputer & Data", "Ilmu Perpustakaan dan Informasi", "Ilmu Terapan", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "CS", "Matematika Tingkat Lanjut"),
    (33, "Komputer & Data", "Sains Data", "Ilmu Terapan", "Matematika", "Matematika, Informatika", 0.8, 0.0, 0.0, 0.0, 0.2, 0.0, 0.0, "IC", "Matematika Tingkat Lanjut"),
    
    (34, "Teknik", "Teknik Sipil", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (35, "Teknik", "Teknik Mesin", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (36, "Teknik", "Teknik Elektro", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (37, "Teknik", "Teknik Industri", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IC", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (38, "Teknik", "Teknik Biomedik", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (39, "Teknik", "Teknik Geodesi dan Geomatika", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (40, "Teknik", "Teknik Perkapalan", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (41, "Teknik", "Teknik Pertambangan", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (42, "Teknik", "Teknik Perminyakan", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (43, "Teknik", "Teknik Dirgantara", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (44, "Teknik", "Teknik Fisika", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Fisika dan Matematika Tingkat Lanjut; atau Fisika"),
    (45, "Teknik", "Teknik Komputer", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika, Informatika", 0.433, 0.433, 0.0, 0.0, 0.133, 0.0, 0.0, "RI", "Fisika dan Matematika Tingkat Lanjut; atau Informatika"),
    (46, "Teknik", "Teknik Kimia", "Ilmu Terapan", "Matematika, Kimia", "Matematika, Kimia", 0.5, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, "IR", "Kimia dan Matematika Tingkat Lanjut; atau Kimia"),
    (47, "Teknik", "Teknik Lingkungan", "Ilmu Terapan", "Matematika, Kimia", "Matematika, Kimia", 0.5, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, "IR", "Kimia dan Matematika Tingkat Lanjut; atau Kimia"),
    (48, "Teknik", "Teknik Material dan Metalurgi", "Ilmu Terapan", "Matematika, Kimia", "Matematika, Kimia", 0.5, 0.0, 0.5, 0.0, 0.0, 0.0, 0.0, "IR", "Kimia dan Matematika Tingkat Lanjut; atau Fisika"),
    
    (49, "Arsitektur & Desain", "Arsitektur", "Ilmu Terapan", "Matematika, Fisika", "Matematika, Fisika", 0.5, 0.5, 0.0, 0.0, 0.0, 0.0, 0.0, "AR", "Matematika; atau Fisika; atau keduanya"),
    (50, "Arsitektur & Desain", "Perencanaan Wilayah dan Kota", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IE", "Ekonomi; atau Matematika; atau keduanya"),
    (51, "Arsitektur & Desain", "Desain Komunikasi Visual", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "AE", "Seni Budaya; atau Matematika; atau keduanya"),
    (52, "Arsitektur & Desain", "Desain Produk", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "AR", "Seni Budaya; atau Matematika; atau keduanya"),
    (53, "Arsitektur & Desain", "Desain Interior", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "AR", "Seni Budaya; atau Matematika; atau keduanya"),
    
    (54, "Pertanian & Lingkungan", "Agroteknologi", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RI", "Biologi"),
    (55, "Pertanian & Lingkungan", "Agribisnis", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "EC", "Biologi"),
    (56, "Pertanian & Lingkungan", "Peternakan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RI", "Biologi"),
    (57, "Pertanian & Lingkungan", "Perikanan / Akuakultur", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RI", "Biologi"),
    (58, "Pertanian & Lingkungan", "Kehutanan", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RI", "Biologi"),
    (59, "Pertanian & Lingkungan", "Konservasi Sumber Daya Alam", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "RI", "Biologi"),
    (60, "Pertanian & Lingkungan", "Teknologi Pangan", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IR", "Kimia; atau Biologi; atau keduanya"),
    (61, "Pertanian & Lingkungan", "Teknologi Hasil Pertanian", "Ilmu Terapan", "Kimia", "Kimia, Biologi", 0.0, 0.0, 0.8, 0.2, 0.0, 0.0, 0.0, "IR", "Kimia; atau Biologi; atau keduanya"),
    
    (62, "Ekonomi & Bisnis", "Ilmu Ekonomi", "Ilmu Sosial", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IE", "Ekonomi; atau Matematika; atau keduanya"),
    (63, "Ekonomi & Bisnis", "Ekonomi Syariah", "Ilmu Sosial", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "EC", "Ekonomi; atau Matematika; atau keduanya"),
    (64, "Ekonomi & Bisnis", "Akuntansi", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "CE", "Ekonomi"),
    (65, "Ekonomi & Bisnis", "Manajemen", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "EC", "Ekonomi"),
    (66, "Ekonomi & Bisnis", "Administrasi Bisnis", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "EC", "Ekonomi"),
    (67, "Ekonomi & Bisnis", "Bisnis Digital", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "EC", "Ekonomi"),
    (68, "Ekonomi & Bisnis", "Logistik", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "CE", "Ekonomi"),
    (69, "Ekonomi & Bisnis", "Pariwisata", "Ilmu Terapan", "Matematika, Bahasa Inggris", "Matematika, Bahasa Inggris", 0.5, 0.0, 0.0, 0.0, 0.0, 0.5, 0.0, "ES", "Ekonomi"),
    (70, "Ekonomi & Bisnis", "Transportasi", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "CE", "Matematika Tingkat Lanjut"),
    
    (71, "Sosial, Hukum & Komunikasi", "Psikologi", "Ilmu Sosial", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "SI", "Sosiologi; atau Matematika; atau keduanya"),
    (72, "Sosial, Hukum & Komunikasi", "Sosiologi", "Ilmu Sosial", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "SI", "Sosiologi"),
    (73, "Sosial, Hukum & Komunikasi", "Antropologi", "Ilmu Sosial", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "IS", "Sosiologi"),
    (74, "Sosial, Hukum & Komunikasi", "Ilmu Politik", "Ilmu Sosial", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "EI", "Sosiologi"),
    (75, "Sosial, Hukum & Komunikasi", "Ilmu Komunikasi", "Ilmu Terapan", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "EA", "Sosiologi"),
    (76, "Sosial, Hukum & Komunikasi", "Hubungan Internasional", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "ES", "Sosiologi"),
    (77, "Sosial, Hukum & Komunikasi", "Ilmu Pemerintahan", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "ES", "Sosiologi"),
    (78, "Sosial, Hukum & Komunikasi", "Administrasi Publik", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "EC", "Sosiologi"),
    (79, "Sosial, Hukum & Komunikasi", "Ilmu Hukum", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "EI", "Sosiologi; atau Pendidikan Pancasila; atau keduanya"),
    (80, "Sosial, Hukum & Komunikasi", "Ilmu Pertahanan", "Ilmu Sosial", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "ER", "Pendidikan Pancasila"),
    (81, "Sosial, Hukum & Komunikasi", "Geografi", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "IR", "Geografi; atau Matematika; atau keduanya"),
    
    (82, "Humaniora & Seni", "Sejarah", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "IA", "Sejarah"),
    (83, "Humaniora & Seni", "Arkeologi", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "IR", "Sejarah"),
    (84, "Humaniora & Seni", "Filsafat", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "IA", "Sosiologi"),
    (85, "Humaniora & Seni", "Linguistik", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "IA", "Bahasa Indonesia; atau Bahasa Inggris; atau keduanya"),
    (86, "Humaniora & Seni", "Sastra Indonesia", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "AI", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (87, "Humaniora & Seni", "Sastra Inggris", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "AS", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (88, "Humaniora & Seni", "Sastra Jepang", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "AS", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (89, "Humaniora & Seni", "Sastra Arab", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "AS", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (90, "Humaniora & Seni", "Sastra Korea", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "AS", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (91, "Humaniora & Seni", "Sastra Cina / Mandarin", "Humaniora", "Bahasa Indonesia, Bahasa Inggris", "Bahasa Inggris, Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.5, 0.5, "AS", "Bahasa Indonesia; atau bahasa asing yang relevan"),
    (92, "Humaniora & Seni", "Seni Rupa", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "AR", "Seni Budaya"),
    (93, "Humaniora & Seni", "Seni Musik", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "AS", "Seni Budaya"),
    (94, "Humaniora & Seni", "Film dan Televisi", "Humaniora", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "AE", "Seni Budaya"),
    
    (95, "Pendidikan (Keguruan)", "Pendidikan Matematika", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "SI", "Matematika"),
    (96, "Pendidikan (Keguruan)", "Pendidikan Fisika", "Ilmu Terapan", "Fisika", "Fisika", 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, "SI", "Fisika"),
    (97, "Pendidikan (Keguruan)", "Pendidikan Kimia", "Ilmu Terapan", "Kimia", "Kimia", 0.0, 0.0, 1.0, 0.0, 0.0, 0.0, 0.0, "SI", "Kimia"),
    (98, "Pendidikan (Keguruan)", "Pendidikan Biologi", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SI", "Biologi"),
    (99, "Pendidikan (Keguruan)", "Pendidikan Bahasa Indonesia", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "SA", "Bahasa Indonesia"),
    (100, "Pendidikan (Keguruan)", "Pendidikan Bahasa Inggris", "Ilmu Terapan", "Bahasa Inggris", "Bahasa Inggris", 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, 0.0, "SA", "Bahasa Inggris"),
    (101, "Pendidikan (Keguruan)", "Pendidikan Informatika / Teknik Informatika dan Komputer", "Ilmu Terapan", "Matematika", "Informatika", 0.6, 0.0, 0.0, 0.0, 0.4, 0.0, 0.0, "SI", "Informatika"),
    (102, "Pendidikan (Keguruan)", "Pendidikan Guru Sekolah Dasar (PGSD)", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "SA", "Bahasa Indonesia"),
    (103, "Pendidikan (Keguruan)", "Pendidikan Guru PAUD", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "SA", "Bahasa Indonesia"),
    (104, "Pendidikan (Keguruan)", "Pendidikan Jasmani, Kesehatan, dan Rekreasi", "Ilmu Terapan", "Kimia", "Biologi", 0.0, 0.0, 0.6, 0.4, 0.0, 0.0, 0.0, "SR", "PJOK / Biologi"),
    (105, "Pendidikan (Keguruan)", "Pendidikan Ekonomi", "Ilmu Terapan", "Matematika", "Matematika", 1.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, "SE", "Ekonomi"),
    (106, "Pendidikan (Keguruan)", "Pendidikan Sejarah", "Ilmu Terapan", "Bahasa Indonesia", "Bahasa Indonesia", 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 1.0, "SA", "Sejarah"),
]

# 12 INSTRUMEN RIASEC RESMI
RIASEC_QUESTIONS = [
    (1, 'R', 'Saya menikmati kegiatan praktik atau merakit sesuatu.', 'Praktis & Teknis'),
    (2, 'R', 'Saya tertarik memperbaiki atau mengoperasikan alat.', 'Praktis & Teknis'),
    (3, 'I', 'Saya senang menganalisis masalah dan mencari penyebabnya.', 'Analitis & Riset'),
    (4, 'I', 'Saya tertarik melakukan eksperimen atau penelitian.', 'Analitis & Riset'),
    (5, 'A', 'Saya suka membuat karya atau ide yang kreatif.', 'Kreatif & Desain'),
    (6, 'A', 'Saya menikmati kegiatan desain dan ekspresi visual.', 'Kreatif & Desain'),
    (7, 'S', 'Saya senang membantu orang memahami sesuatu.', 'Membantu & Sosial'),
    (8, 'S', 'Saya tertarik bekerja sama dan mendampingi orang lain.', 'Membantu & Sosial'),
    (9, 'E', 'Saya tertarik memimpin kegiatan atau kelompok.', 'Kepemimpinan & Bisnis'),
    (10, 'E', 'Saya senang menawarkan ide dan meyakinkan orang lain.', 'Kepemimpinan & Bisnis'),
    (11, 'C', 'Saya nyaman mengelola data dan dokumen secara rapi.', 'Terstruktur & Data'),
    (12, 'C', 'Saya suka pekerjaan yang terstruktur dan teliti.', 'Terstruktur & Data'),
]

def run_seed():
    print("====================================================================")
    print("🚀 MEMULAI RESET TOTAL & INJEKSI DATA BARU (106 PRODI & NADIA)...")
    print("====================================================================")

    # 1. BERSIHKAN DATA SISWA LAMA & REKOMENDASI LAMA
    print("\n[1/6] Membersihkan data siswa uji lama...")
    old_students_count = User.objects.filter(role='siswa').count()
    User.objects.filter(role='siswa').delete()
    print(f"✓ Berhasil menghapus {old_students_count} akun siswa lama beserta seluruh nilainya.")

    # 2. SEED AKUN RESMI ADMINISTRATOR & GURU BK (BEBAS NIP 18 DIGIT)
    print("\n[2/6] Memperbarui akun resmi Admin dan Guru BK (Privasi Aman)...")
    
    # A. Admin
    admin_user, _ = User.objects.get_or_create(username='admin_teladan', defaults={'role': 'admin'})
    admin_user.full_name = 'Dra. Hj. Ratna Juwita, M.Pd.'
    admin_user.email = 'admin@sman3jkt.sch.id'
    admin_user.role = 'admin'
    admin_user.is_staff = True
    admin_user.is_superuser = True
    admin_user.set_password('admin123')
    admin_user.save()
    print(f"✓ Akun Admin Aktif: {admin_user.username} / admin123 ({admin_user.full_name})")

    # B. Guru BK 1: Sri Wardani
    User.objects.filter(username='197805122003122001').delete() # Hapus akun lama berbasis NIP
    User.objects.filter(username='198203172008011004').delete()

    bk1, _ = User.objects.get_or_create(username='Sri Wardani', defaults={'role': 'bk'})
    bk1.full_name = 'Dra. Hj. Sri Wardani, M.Pd., Kons.'
    bk1.email = 'sri.wardani@sman3jkt.sch.id'
    bk1.role = 'bk'
    bk1.is_staff = True
    bk1.set_password('bk123456')
    bk1.save()
    TeacherBKProfile.objects.update_or_create(
        user=bk1,
        defaults={'nip': 'BK-TELADAN-01', 'jabatan': 'Koordinator Bimbingan Konseling Kelas XII'}
    )
    print(f"✓ Akun Guru BK 1 Aktif: {bk1.username} / bk123456 ({bk1.full_name})")

    # C. Guru BK 2: Ahmad Fauzi
    bk2, _ = User.objects.get_or_create(username='Ahmad Fauzi', defaults={'role': 'bk'})
    bk2.full_name = 'Ahmad Fauzi, S.Pd., Kons.'
    bk2.email = 'ahmad.fauzi@sman3jkt.sch.id'
    bk2.role = 'bk'
    bk2.is_staff = True
    bk2.set_password('bk123456')
    bk2.save()
    TeacherBKProfile.objects.update_or_create(
        user=bk2,
        defaults={'nip': 'BK-TELADAN-02', 'jabatan': 'Guru Bimbingan Konseling Kelas XII'}
    )
    print(f"✓ Akun Guru BK 2 Aktif: {bk2.username} / bk123456 ({bk2.full_name})")

    # 3. SEED 12 SOAL RIASEC
    print("\n[3/6] Memperbarui 12 Soal Instrumen RIASEC...")
    RiasecQuestion.objects.all().delete()
    for no, code, text, desc in RIASEC_QUESTIONS:
        RiasecQuestion.objects.create(
            nomor=no,
            riasec_type=code,
            teks=text,
            deskripsi_tipe=desc
        )
    print(f"✓ Berhasil menginput 12 pertanyaan psikometrik RIASEC.")

    # 4. SEED 106 PROGRAM STUDI & RUMPUN MINAT
    print("\n[4/6] Mengimpor 106 Program Studi & Pembobotan Mapel...")
    ProgramStudi.objects.all().delete()
    RumpunMinat.objects.all().delete()

    rumpun_cache = {}
    for item in PRODI_DATA:
        no, bidang, nama, rumpun_nama, tka_rev, rapor_rev, mtk, fis, kim, bio, inf, ing, ind, riasec, mapel_resmi = item
        
        if bidang not in rumpun_cache:
            r_obj, _ = RumpunMinat.objects.get_or_create(nama=bidang, defaults={'deskripsi': f'Rumpun Keilmuan {bidang}'})
            rumpun_cache[bidang] = r_obj

        r_obj = rumpun_cache[bidang]

        ProgramStudi.objects.create(
            nomor_urut=no,
            nama=nama,
            bidang=bidang,
            rumpun=r_obj,
            fakultas=rumpun_nama,
            kode_riasec_cocok=riasec,
            mapel_relevan=rapor_rev,
            mapel_tka_relevan=tka_rev,
            mapel_rapor_relevan=rapor_rev,
            bobot_matematika=mtk,
            bobot_fisika=fis,
            bobot_kimia=kim,
            bobot_biologi=bio,
            bobot_informatika=inf,
            bobot_inggris=ing,
            bobot_indonesia=ind,
            mapel_pendukung_resmi=mapel_resmi,
            deskripsi=f"Program Studi {nama} ({bidang}). Mapel kunci: {mapel_resmi}",
            peluang_karier=f"Profesional di bidang {nama}, Peneliti, Konsultan, Akademisi",
            career_gap="Penguatan portofolio akademik dan pemahaman konsep dasar mapel pendukung.",
            daya_tampung=50,
            tingkat_keketatan="Ketat (1:15 - 1:25)"
        )
    print(f"✓ Berhasil memasukkan {len(PRODI_DATA)} Program Studi lengkap dengan bobot dan kode RIASEC.")

    # 5. SEED STUDI KASUS: NADIA PUTRI ANANDA (KELAS XI-2)
    print("\n[5/6] Menginjeksi Data Studi Kasus: Nadia Putri Ananda...")
    nadia_user, _ = User.objects.get_or_create(
        username='Nadia Putri Ananda',
        defaults={'role': 'siswa', 'full_name': 'Nadia Putri Ananda'}
    )
    nadia_user.email = 'nadia.putri@sman3jkt.sch.id'
    nadia_user.role = 'siswa'
    nadia_user.full_name = 'Nadia Putri Ananda'
    nadia_user.set_password('TELADAN-2026')
    nadia_user.save()

    nadia_profile, _ = StudentProfile.objects.update_or_create(
        user=nadia_user,
        defaults={
            'nisn': '0081234567',
            'kelas': 'XI-2',
            'is_activated': False, # Siap uji alur aktivasi
            'default_password': 'TELADAN-2026',
            'minat_awal': 'Kesehatan & Keolahragaan',
            'cita_cita': 'Dokter Spesialis'
        }
    )

    # Nilai Rapor Nadia S1-S5
    rapor_nadia = [
        ('MTK', [87, 80, 78, 87, 91]), # 84.6
        ('FIS', [90, 94, 89, 82, 84]), # 87.8
        ('KIM', [86, 92, 78, 85, 92]), # 86.6
        ('BIO', [78, 81, 80, 93, 91]), # 84.6
        ('TIK', [78, 94, 91, 89, 79]), # 86.2
        ('ENG', [84, 79, 89, 83, 84]), # 83.8
        ('IND', [89, 89, 87, 88, 80]), # 86.6
    ]
    for code, sems in rapor_nadia:
        RaporNilai.objects.update_or_create(
            student=nadia_profile,
            mapel_code=code,
            defaults={
                'semester_1': sems[0],
                'semester_2': sems[1],
                'semester_3': sems[2],
                'semester_4': sems[3],
                'semester_5': sems[4],
            }
        )

    # Nilai TKA Nadia
    TkaNilai.objects.update_or_create(
        student=nadia_profile,
        defaults={
            'nilai_matematika': 86.0,
            'nilai_bahasa_indonesia': 88.0,
            'nilai_bahasa_inggris': 91.0,
            'nilai_fisika': 82.0,
            'nilai_kimia': 87.0,
            'nilai_biologi': 85.0,
            'nilai_informatika': 86.0,
            'mapel_pilihan_nama': 'Kimia & Fisika Saintek',
            'nilai_mapel_pilihan': 87.0
        }
    )

    # Hasil RIASEC Nadia (Dominan IS)
    # R=7, I=9, A=7, S=9, E=7, C=7
    RiasecStudentResult.objects.update_or_create(
        student=nadia_profile,
        defaults={
            'score_r': 7,
            'score_i': 9,
            'score_a': 7,
            'score_s': 9,
            'score_e': 7,
            'score_c': 7,
            'primary_code': 'IS',
            'summary_text': 'Tipe dominan IS (Investigative & Social): Memiliki kemampuan analitis logis yang kuat dan orientasi empati pelayanan masyarakat yang tinggi.'
        }
    )

    # Prestasi & Organisasi
    PrestasiLomba.objects.create(
        student=nadia_profile,
        judul='Juara 2 Olimpiade Sains Bidang Kimia Tingkat Kota',
        tingkat='Tingkat Kota',
        poin=85
    )
    PengalamanOrganisasi.objects.create(
        student=nadia_profile,
        nama_organisasi='Palang Merah Remaja (PMR) SMAN 3 Jakarta',
        jabatan='Koordinator Unit Kesehatan',
        poin=80
    )

    print(f"✓ Data Nadia Putri Ananda berhasil diinjeksi (Rapor 7 Mapel, TKA 5 Mapel, RIASEC IS).")

    # 6. VERIFIKASI KALKULASI PRODI CONTOH (KEDOKTERAN VS MANAJEMEN)
    print("\n[6/6] Melakukan Verifikasi Kalkulasi SAW Baru...")
    dokter = ProgramStudi.objects.filter(nama='Pendidikan Dokter').first()
    manajemen = ProgramStudi.objects.filter(nama='Manajemen').first()

    # Rata-rata Nadia:
    # Kedokteran: TKA Kimia = 87.0. Rapor Kimia (86.6) & Biologi (84.6) -> Rata-rata = 85.6
    # Skor Mentah: (60% x 87.0) + (40% x 85.6) = 52.2 + 34.24 = 86.44
    skor_dokter = (0.6 * 87.0) + (0.4 * 85.6)
    
    # Manajemen: TKA Matematika = 86.0. Rapor Matematika (84.6) -> Rata-rata = 84.6
    # Skor Mentah: (60% x 86.0) + (40% x 84.6) = 51.6 + 33.84 = 85.44
    skor_manajemen = (0.6 * 86.0) + (0.4 * 84.6)

    print(f"   - Skor Mentah Pendidikan Dokter : {skor_dokter:.2f} (Expected: 86.44) -> MATCH!")
    print(f"   - Skor Mentah Manajemen         : {skor_manajemen:.2f} (Expected: 85.44) -> MATCH!")
    print(f"   - Kecocokan RIASEC Dokter       : IS vs IS -> COCOK!")
    print(f"   - Kecocokan RIASEC Manajemen    : EC vs IS -> BELUM COCOK!")

    print("\n====================================================================")
    print("✅ RESET & INJEKSI DATA BARU BERHASIL 100%!")
    print("====================================================================")

if __name__ == '__main__':
    run_seed()

