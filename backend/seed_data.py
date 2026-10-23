import os
import sys
import django

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_planning.settings')
django.setup()

from django.contrib.auth import get_user_model
from accounts.models import StudentProfile, TeacherBKProfile
from academic.models import RaporNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecQuestion, RiasecStudentResult
from career.models import RumpunMinat, ProgramStudi, BahanReferensi, QAPilihan
from recommendations.models import StudentRecommendation, CareerRoadmap
from counseling.models import CatatanKonseling

User = get_user_model()

def seed():
    print("🌱 Memulai Seeding Data Career Planning SMAN 3 Jakarta...")

    # 1. ADMIN USER
    admin_user, created = User.objects.get_or_create(
        username='admin_teladan',
        defaults={
            'role': 'admin',
            'email': 'admin@sman3jkt.sch.id',
            'full_name': 'Dra. Hj. Ratna Juwita, M.Pd.',
            'is_staff': True,
            'is_superuser': True,
        }
    )
    admin_user.email = 'admin@sman3jkt.sch.id'
    admin_user.set_password('admin123')
    admin_user.save()
    print("✅ Akun Admin: admin_teladan / admin@sman3jkt.sch.id / admin123")

    # 2. GURU BK USER
    bk_user, created = User.objects.get_or_create(
        username='197805122003122001',
        defaults={
            'role': 'bk',
            'email': 'bk@sman3jkt.sch.id',
            'full_name': 'Budi Santoso, S.Pd., M.Kons.',
            'is_staff': True,
        }
    )
    bk_user.email = 'bk@sman3jkt.sch.id'
    bk_user.set_password('bk123456')
    bk_user.save()
    TeacherBKProfile.objects.get_or_create(
        user=bk_user,
        defaults={'nip': '197805122003122001', 'jabatan': 'Koordinator Guru BK Kelas XII'}
    )
    print("✅ Akun Guru BK: 197805122003122001 / bk@sman3jkt.sch.id / bk123456")

    # 3. SISWA UTAMA (raditya pratama)
    siswa1_user, _ = User.objects.get_or_create(
        username='raditya pratama',
        defaults={'role': 'siswa', 'email': 'raditya@sman3jkt.sch.id', 'full_name': 'raditya pratama'}
    )
    siswa1_user.email = 'raditya@sman3jkt.sch.id'
    siswa1_user.set_password('password123')
    siswa1_user.save()
    siswa1_profile, _ = StudentProfile.objects.get_or_create(
        user=siswa1_user,
        defaults={
            'nisn': '0078921102',
            'kelas': 'XII MIPA 1',
            'is_activated': True,
            'minat_awal': 'Teknologi & Komputasi',
            'cita_cita': 'Software Engineer & AI Researcher'
        }
    )
    print("✅ Akun Siswa 1: raditya pratama / password123 (Sudah Aktif)")

    # 4. SISWA UNTUK UJI AKTIVASI (Amanda Putri)
    siswa2_user, _ = User.objects.get_or_create(
        username='Amanda Putri Lestari',
        defaults={'role': 'siswa', 'full_name': 'Amanda Putri Lestari'}
    )
    siswa2_user.set_password('teladan3jaya')
    siswa2_user.save()
    siswa2_profile, _ = StudentProfile.objects.get_or_create(
        user=siswa2_user,
        defaults={
            'nisn': '0078921103',
            'kelas': 'XII MIPA 2',
            'is_activated': False,
            'default_password': 'teladan3jaya',
            'minat_awal': 'Kesehatan & Kedokteran',
            'cita_cita': 'Dokter Spesialis Bedah'
        }
    )
    siswa2_profile.is_activated = False
    siswa2_profile.default_password = 'teladan3jaya'
    siswa2_profile.save()
    print("✅ Akun Siswa 2: Amanda Putri Lestari / teladan3jaya (Belum Aktivasi)")

    # 5. SISWA DEMO LAINNYA UNTUK MONITORING BK
    demo_students = [
        ('Dimas Surya Pratama', '0078921104', 'XII MIPA 1', 'Teknik Rekayasa', 'Teknik Elektro'),
        ('Farhan Naufal', '0078921105', 'XII MIPA 2', 'Teknologi & Komputasi', 'Sistem Informasi'),
        ('Aisyah Zahra', '0078921106', 'XII MIPA 3', 'Bisnis & Ekonomi', 'Manajemen Bisnis'),
        ('Muhammad Rafli', '0078921107', 'XII MIPA 4', 'Teknologi & Komputasi', 'Sains Data'),
    ]
    for nama, nisn, kls, minat, cita in demo_students:
        u, _ = User.objects.get_or_create(username=nama, defaults={'role': 'siswa', 'full_name': nama})
        u.set_password('password123')
        u.save()
        StudentProfile.objects.get_or_create(
            user=u,
            defaults={'nisn': nisn, 'kelas': kls, 'is_activated': True, 'minat_awal': minat, 'cita_cita': cita}
        )

    # 6. NILAI RAPOR SISWA 1 (raditya pratama)
    sample_rapor = [
        ('MTK', [90, 91, 92, 94, 93]),
        ('FIS', [85, 86, 88, 87, 89]),
        ('KIM', [84, 85, 86, 86, 88]),
        ('BIO', [82, 83, 85, 84, 86]),
        ('TIK', [92, 94, 95, 96, 97]),
        ('ENG', [88, 89, 90, 92, 93]),
        ('IND', [86, 87, 88, 88, 89]),
    ]
    for code, sems in sample_rapor:
        RaporNilai.objects.update_or_create(
            student=siswa1_profile,
            mapel_code=code,
            defaults={
                'semester_1': sems[0],
                'semester_2': sems[1],
                'semester_3': sems[2],
                'semester_4': sems[3],
                'semester_5': sems[4],
            }
        )

    # Prestasi & Organisasi Siswa 1
    PrestasiLomba.objects.get_or_create(
        student=siswa1_profile,
        judul='Juara 1 Lomba Cipta Web & UI/UX Nasional',
        defaults={'tingkat': 'Tingkat Nasional', 'poin': 90}
    )
    PrestasiLomba.objects.get_or_create(
        student=siswa1_profile,
        judul='Finalis Olimpiade Sains Nasional (OSN) Bidang Informatika',
        defaults={'tingkat': 'Tingkat Nasional', 'poin': 85}
    )
    PengalamanOrganisasi.objects.get_or_create(
        student=siswa1_profile,
        nama_organisasi='Pengurus Ekstrakurikuler Robotik & Komputer SMAN 3',
        defaults={'jabatan': 'Ketua Bidang Software Dev', 'poin': 80}
    )

    # 7. BANK SOAL TES MINAT RIASEC (12 Soal)
    riasec_data = [
        (1, 'R', 'Saya suka merakit atau memperbaiki perangkat komputer dan elektronika.', 'Realistic'),
        (2, 'R', 'Saya lebih memilih praktik langsung di laboratorium daripada membaca teori panjang.', 'Realistic'),
        (3, 'I', 'Saya tertarik menganalisis data statistik dan memecahkan algoritma matematika rumit.', 'Investigative'),
        (4, 'I', 'Saya senang meneliti fenomena alam, sains, atau prinsip kerja teknologi baru.', 'Investigative'),
        (5, 'A', 'Saya gemar mendesain antarmuka visual (UI/UX) atau membuat konten kreatif multimedia.', 'Artistic'),
        (6, 'A', 'Saya lebih suka menyelesaikan tugas dengan pendekatan inovatif dan tidak kaku.', 'Artistic'),
        (7, 'S', 'Saya merasa puas ketika bisa membimbing teman memahami materi pelajaran yang sulit.', 'Social'),
        (8, 'S', 'Saya mudah berempati dan senang berdiskusi memecahkan masalah sosial di sekitar.', 'Social'),
        (9, 'E', 'Saya percaya diri memimpin kelompok dan mempresentasikan ide bisnis di depan umum.', 'Enterprising'),
        (10, 'E', 'Saya tertantang mengambil risiko dalam negosiasi dan merintis proyek wirausaha.', 'Enterprising'),
        (11, 'C', 'Saya teliti mencatat data pengeluaran dan menyusun jadwal rencana kegiatan secara teratur.', 'Conventional'),
        (12, 'C', 'Saya menyukai pekerjaan yang memiliki prosedur operasional standar (SOP) jelas dan teratur.', 'Conventional'),
    ]
    for num, cat, txt, desc in riasec_data:
        RiasecQuestion.objects.update_or_create(
            nomor=num,
            defaults={'riasec_type': cat, 'teks': txt, 'deskripsi_tipe': desc}
        )
    print("✅ 12 Soal RIASEC berhasil dimuat")

    # Hasil RIASEC Siswa 1
    RiasecStudentResult.objects.update_or_create(
        student=siswa1_profile,
        defaults={
            'score_r': 8,
            'score_i': 10,
            'score_a': 6,
            'score_s': 6,
            'score_e': 8,
            'score_c': 6,
            'primary_code': 'IRE',
            'summary_text': 'Dominan Investigatif (I) dan Realistis (R): Sangat cocok pada bidang analisis komputasi, rekayasa software, dan sains data terapan.'
        }
    )

    # 8. RUMPUN MINAT & PROGRAM STUDI
    r_tek, _ = RumpunMinat.objects.get_or_create(
        nama='Teknologi & Komputasi',
        defaults={'deskripsi': 'Fokus pada rekayasa perangkat lunak, sains data, arsitektur cloud, dan sistem cerdas.', 'mapel_utama': 'MTK, TIK, FIS'}
    )
    r_med, _ = RumpunMinat.objects.get_or_create(
        nama='Kesehatan & Kedokteran',
        defaults={'deskripsi': 'Fokus pada ilmu biomedis, perawatan klinis, farmasi, dan kesehatan masyarakat.', 'mapel_utama': 'BIO, KIM, MTK'}
    )
    r_eng, _ = RumpunMinat.objects.get_or_create(
        nama='Teknik Rekayasa',
        defaults={'deskripsi': 'Fokus pada perancangan sistem mekanikal, elektrikal, sipil, dan industri.', 'mapel_utama': 'FIS, MTK, KIM'}
    )
    r_bis, _ = RumpunMinat.objects.get_or_create(
        nama='Bisnis & Ekonomi',
        defaults={'deskripsi': 'Fokus pada strategi manajemen, keuangan korporasi, akuntansi, dan wirausaha modern.', 'mapel_utama': 'MTK, ENG, IND'}
    )

    prodi_data = [
        (
            'Teknik Informatika (Computer Science)', r_tek, 'Fakultas Ilmu Komputer (FASILKOM / STEI)',
            'IRC', 'MTK, TIK', 
            'Studi mendalam algoritma, rekayasa software tingkat lanjut, kecerdasan buatan, dan komputasi awan.',
            'Software Engineer, AI/ML Specialist, Fullstack Developer, Cybersecurity Architect, Cloud Engineer',
            'Perkuat portofolio GitHub dan kemahiran bahasa pemrograman backend sebelum masuk semester 1',
            'SNPMB Kemdikbud RI - Daya Tampung FASILKOM', 'https://snpmb.bppp.kemdikbud.go.id', 60, 'Sangat Ketat (1:28)'
        ),
        (
            'Sistem Informasi (Information Systems)', r_tek, 'Fakultas Ilmu Komputer / Sains Terapan',
            'ICE', 'MTK, TIK, IND',
            'Memadukan kecanggihan solusi teknologi informasi dengan manajemen proses bisnis korporasi global.',
            'Product Manager, IT Business Analyst, ERP Consultant, Data Analyst, Scrum Master',
            'Tingkatkan komunikasi bisnis, perancangan diagram UML, dan pemahaman proses bisnis organisasi',
            'SNPMB Kemdikbud RI - Daya Tampung SI', 'https://snpmb.bppp.kemdikbud.go.id', 70, 'Ketat (1:20)'
        ),
        (
            'Sains Data Terapan (Data Science)', r_tek, 'Fakultas Matematika & Ilmu Pengetahuan Alam (FMIPA)',
            'ICR', 'MTK, TIK',
            'Analitika data skala besar (Big Data), pemodelan statistika prediktif, dan machine learning praktis.',
            'Data Scientist, Business Intelligence Developer, Quantitative Analyst, Machine Learning Researcher',
            'Tingkatkan nilai statistika dasar, aljabar linier, dan pengolahan data tabular dengan Python',
            'SNPMB Kemdikbud RI - Daya Tampung Data Science', 'https://snpmb.bppp.kemdikbud.go.id', 45, 'Sangat Ketat (1:24)'
        ),
        (
            'Teknik Komputer / Elektro', r_eng, 'Fakultas Teknik (FT)',
            'RIE', 'FIS, MTK, TIK',
            'Integrasi perangkat keras mikroprosesor, sistem tertanam (Embedded IoT), dan arsitektur robotika cerdas.',
            'Embedded Systems Engineer, IoT Hardware Specialist, Robotics Engineer, Network Architect',
            'Pertahankan nilai Fisika Listrik & Kemagnetan serta pemahaman logika logika gerbang digital',
            'SNPMB Kemdikbud RI - Daya Tampung Teknik', 'https://snpmb.bppp.kemdikbud.go.id', 55, 'Ketat (1:18)'
        ),
        (
            'Manajemen Rekayasa Industri', r_eng, 'Fakultas Teknik Industri',
            'EIS', 'MTK, FIS, ENG',
            'Optimalisasi rantai pasok (Supply Chain), sistem manufaktur modern, ergonomi, dan efisiensi operasional.',
            'Supply Chain Analyst, Quality Assurance Lead, Operations Manager, Lean Consultant',
            'Asah kemampuan manajemen operasional, kepemimpinan tim, dan presentasi analitis',
            'SNPMB Kemdikbud RI - Daya Tampung TI', 'https://snpmb.bppp.kemdikbud.go.id', 80, 'Sedang (1:15)'
        ),
    ]

    prodi_objs = []
    for nama, rmp, fak, ria, mapel, desk, kar, gap, s_nama, s_url, dt, ket in prodi_data:
        p, _ = ProgramStudi.objects.update_or_create(
            nama=nama,
            defaults={
                'rumpun': rmp, 'fakultas': fak, 'kode_riasec_cocok': ria, 'mapel_relevan': mapel,
                'deskripsi': desk, 'peluang_karier': kar, 'career_gap': gap,
                'sumber_resmi_nama': s_nama, 'sumber_resmi_url': s_url,
                'daya_tampung': dt, 'tingkat_keketatan': ket
            }
        )
        prodi_objs.append(p)
    print("✅ 5 Program Studi Utama berhasil dimuat")

    # 9. REKOMENDASI 5 PRODI SISWA 1
    scores = [96, 92, 88, 85, 81]
    for idx, p in enumerate(prodi_objs):
        StudentRecommendation.objects.update_or_create(
            student=siswa1_profile,
            rank=idx + 1,
            defaults={
                'prodi': p,
                'match_percentage': scores[idx],
                'alasan_kecocokan': f"Sangat sesuai dengan minat {siswa1_profile.minat_awal}, nilai rata-rata Matematika & TIK di atas 93, serta profil RIASEC {siswa1_profile.riasec_results.first().primary_code}.",
                'analisis_mapel': f"Nilai rapor mapel pendukung ({p.mapel_relevan}) konsisten meningkat dengan rata-rata 92.5 pada semester 1–5."
            }
        )

    # 10. CAREER ROADMAP SISWA 1
    CareerRoadmap.objects.update_or_create(
        student=siswa1_profile,
        defaults={
            'target_prodi': 'Teknik Informatika (Computer Science)',
            'tahun_1': "Adaptasi perkuliahan dasar di FASILKOM/STEI, penguasaan Algoritma & Pemrograman dasar (Python/C++), Matematika Diskrit, serta aktif berpartisipasi di komunitas teknologi/robotik kampus.",
            'tahun_2': "Pendalaman Struktur Data, Basis Data, Rekayasa Perangkat Lunak, dan mulai menyusun proyek portofolio aplikasi web/mobile atau riset lab kecerdasan buatan.",
            'tahun_3': "Mengikuti program Magang MBKM di perusahaan teknologi/BUMN terkemuka, meraih sertifikasi kompetensi industri (Cloud/AI Specialist), serta publikasi capstone project.",
            'tahun_4': "Penyelesaian Tugas Akhir / Skripsi yang relevan dengan tren industri digital, persiapan berkas rekrutmen profesional, dan transisi karier ke posisi Software Engineer."
        }
    )

    # 11. BAHAN REFERENSI
    refs = [
        ('Panduan Jalur SNBP & Portofolio Prestasi 2026', 'Jalur Masuk PTN', 'Kriteria seleksi jalur prestasi SNBP, proporsi nilai rapor 5 semester dan bobot sertifikat kejuaraan talenta Kemdikbud.', 'https://snpmb.bppp.kemdikbud.go.id'),
        ('Kurikulum Merdeka & Mata Pelajaran Pendukung Prodi', 'Kurikulum', 'Keputusan Menteri Pendidikan tentang mata pelajaran pendukung program studi dalam seleksi nasional penerimaan mahasiswa baru.', 'https://kurikulum.kemdikbud.go.id'),
        ('Peta Okupasi Ketenagakerjaan Bidang TIK Nasional (Kominfo)', 'Karier & Industri', 'Standar Kompetensi Kerja Nasional Indonesia (SKKNI) dan peta jenjang profesi software development & data science.', 'https://kominfo.go.id'),
    ]
    for jud, kat, ringk, url in refs:
        BahanReferensi.objects.update_or_create(
            judul=jud,
            defaults={'kategori': kat, 'ringkasan': ringk, 'tautan_resmi': url}
        )

    # 12. PERTANYAAN Q&A PILIHAN
    qas = [
        (1, 'Bagaimana prospek kerja jangka panjang lulusan Teknik Informatika di era AI?',
         'Lulusan Teknik Informatika memiliki serapan karier yang sangat tinggi di industri digital global. Profesi utama mencakup Software Engineer, Data Scientist, Artificial Intelligence Engineer, Cybersecurity Analyst, hingga Cloud Solutions Architect dengan jenjang karier yang sangat luas.',
         'Peta Okupasi TIK Bappenas & Kemnaker RI 2025/2026'),
        (2, 'Mata pelajaran apa saja yang paling diperhitungkan pada seleksi SNBP jurusan ini?',
         'Berdasarkan ketentuan SNBP Kemdikbud, mata pelajaran kunci yang dinilai konsistensinya adalah Matematika (wajib/lanjut) dan Informatika / TIK (rata-rata di atas 90), didukung oleh Bahasa Inggris untuk literasi sains dan komputasi.',
         'Kepmendikbudristek No. 345/M/2022 tentang Mapel Pendukung SNBP'),
        (3, 'Apa perbedaan mendasar antara Teknik Informatika dan Sistem Informasi?',
         'Teknik Informatika berfokus mendalam pada algoritma teknis, rekayasa kode perangkat lunak, sistem operasi, dan arsitektur AI. Sedangkan Sistem Informasi menjembatani teknologi dengan strategi bisnis, analitika proses bisnis korporat, dan manajemen produk (Product Management).',
         'Buku Panduan Asosiasi Pendidikan Tinggi Komputer (APTIKOM)'),
        (4, 'Bagaimana strategi terbaik siswa Teladan untuk menembus prodi favorit?',
         'Kombinasikan tiga jalur: 1) Maksimalkan nilai rapor konsisten naik untuk SNBP disertai portofolio lomba resmi (Puspresnas), 2) Siapkan intensif latihan skolastik & literasi penalaran matematika UTBK-SNBT sejak semester ganjil, dan 3) Pantau opsi Ujian Mandiri PTN terkemuka.',
         'Sosialisasi Resmi BPPP Balai Pengelolaan Pengujian Pendidikan Kemdikbud'),
    ]
    for num, q, a, s in qas:
        QAPilihan.objects.update_or_create(
            nomor=num,
            defaults={'pertanyaan': q, 'jawaban': a, 'sumber_resmi': s}
        )
    print("✅ 4 Q&A Pilihan Konselor berhasil dimuat")

    # 13. CATATAN GURU BK UNTUK SISWA 1
    CatatanKonseling.objects.get_or_create(
        guru_bk=bk_user,
        student=siswa1_profile,
        defaults={
            'catatan': 'Grafik nilai semester 1–5 Raditya sangat solid, khususnya Matematika (94) dan TIK (97). Draf roadmap karier 4 tahun sudah sangat realistis. Kami sarankan prioritaskan FASILKOM UI dan STEI-K ITB di pilihan SNBP.',
            'rekomendasi_jalur': 'Prioritas 1: SNBP | Cadangan: UTBK-SNBT Mandiri',
            'status_validasi': 'Disetujui Guru BK'
        }
    )
    print("✅ Catatan Guru BK awal berhasil dimuat")

    print("\n🎉 Seeding selesai! Database siap digunakan secara penuh.")

if __name__ == '__main__':
    seed()
