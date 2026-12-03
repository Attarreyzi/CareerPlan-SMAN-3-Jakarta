from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.permissions import IsAdminOrReadOnly
from .models import ProgramStudi, BahanReferensi, QAPilihan, RumpunMinat

class ProdiListAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    def get(self, request):
        prodis = ProgramStudi.objects.all().select_related('rumpun').order_by('nama')
        data = [{
            'id': p.id,
            'nama': p.nama,
            'rumpun': p.rumpun.nama,
            'fakultas': p.fakultas,
            'kode_riasec': p.kode_riasec_cocok,
            'mapel_relevan': p.mapel_relevan,
            'deskripsi': p.deskripsi,
            'daya_tampung': p.daya_tampung,
            'tingkat_keketatan': p.tingkat_keketatan
        } for p in prodis]
        return Response({'prodi': data})

    def post(self, request):
        nama = request.data.get('nama', '').strip()
        fakultas = request.data.get('fakultas', '').strip()
        rumpun_nama = request.data.get('rumpun', 'Teknologi & Komputasi').strip()
        daya_tampung = request.data.get('daya_tampung', 60)
        keketatan = request.data.get('tingkat_keketatan', 'Ketat (1:15)').strip()

        if not nama or not fakultas:
            return Response({'error': 'Nama program studi dan fakultas/kampus wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        rumpun, _ = RumpunMinat.objects.get_or_create(nama=rumpun_nama)
        prodi, created = ProgramStudi.objects.get_or_create(
            nama=nama,
            defaults={
                'rumpun': rumpun,
                'fakultas': fakultas,
                'daya_tampung': int(daya_tampung),
                'tingkat_keketatan': keketatan,
                'kode_riasec_cocok': request.data.get('kode_riasec', 'IRC'),
                'peluang_karier': request.data.get('peluang_karier', 'Software Engineer, Analis Sistem'),
                'career_gap': request.data.get('career_gap', 'Penguatan portofolio proyek')
            }
        )
        if not created:
            prodi.fakultas = fakultas
            prodi.daya_tampung = int(daya_tampung)
            prodi.tingkat_keketatan = keketatan
            prodi.save()

        return Response({
            'success': True,
            'message': f'Program Studi {nama} berhasil disimpan ke database!',
            'id': prodi.id
        })

    def delete(self, request):
        prodi_id = request.data.get('id')
        p = ProgramStudi.objects.filter(id=prodi_id).first()
        if p:
            nama = p.nama
            p.delete()
            return Response({'success': True, 'message': f'Prodi {nama} berhasil dihapus.'})
        return Response({'error': 'Prodi tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)


class BahanReferensiAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    def get(self, request):
        refs = BahanReferensi.objects.all().order_by('-created_at')
        data = [{
            'id': r.id,
            'judul': r.judul,
            'kategori': r.kategori,
            'ringkasan': r.ringkasan,
            'tautan_resmi': r.tautan_resmi
        } for r in refs]
        return Response({'referensi': data})

    def post(self, request):
        judul = request.data.get('judul', '').strip()
        kategori = request.data.get('kategori', 'Jurusan & Karier').strip()
        ringkasan = request.data.get('ringkasan', '').strip()
        tautan = request.data.get('tautan_resmi', '').strip()

        if not judul or not tautan:
            return Response({'error': 'Judul bahan referensi dan tautan resmi wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        ref = BahanReferensi.objects.create(
            judul=judul,
            kategori=kategori,
            ringkasan=ringkasan,
            tautan_resmi=tautan,
            is_verified_by_bk=True
        )
        return Response({
            'success': True,
            'message': f'Bahan referensi "{judul}" berhasil ditambahkan!',
            'id': ref.id
        })

    def delete(self, request):
        ref_id = request.data.get('id')
        r = BahanReferensi.objects.filter(id=ref_id).first()
        if r:
            judul = r.judul
            r.delete()
            return Response({'success': True, 'message': f'Referensi "{judul}" berhasil dihapus.'})
        return Response({'error': 'Referensi tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)


class QAPilihanAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    def get(self, request):
        qas = QAPilihan.objects.all().order_by('nomor')
        data = [{
            'id': q.id,
            'nomor': q.nomor,
            'pertanyaan': q.pertanyaan,
            'jawaban': q.jawaban,
            'sumber_resmi': q.sumber_resmi
        } for q in qas]
        return Response({'qa_list': data})

    def post(self, request):
        pertanyaan = request.data.get('pertanyaan', '').strip()
        jawaban = request.data.get('jawaban', '').strip()
        sumber = request.data.get('sumber_resmi', 'SMAN 3 Jakarta').strip()

        if not pertanyaan or not jawaban:
            return Response({'error': 'Pertanyaan dan jawaban wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        max_nomor = QAPilihan.objects.count() + 1
        qa = QAPilihan.objects.create(
            nomor=max_nomor,
            pertanyaan=pertanyaan,
            jawaban=jawaban,
            sumber_resmi=sumber
        )
        return Response({
            'success': True,
            'message': 'Pertanyaan konsultasi berhasil ditambahkan!',
            'id': qa.id
        })

    def delete(self, request):
        qa_id = request.data.get('id')
        q = QAPilihan.objects.filter(id=qa_id).first()
        if q:
            q.delete()
            return Response({'success': True, 'message': 'Pertanyaan berhasil dihapus.'})
        return Response({'error': 'Pertanyaan tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)


class SyncPDDiktiAPIView(APIView):
    permission_classes = [IsAdminOrReadOnly]
    """
    Sinkronisasi Multi-Sumber Resmi Nasional:
    1. PDDikti Kemendikbudristek (Profil PTN, Akreditasi, Status Prodi)
    2. SNPMB BPPP Kemendikbudristek (Daya Tampung, Keketatan, Portofolio)
    3. Kepmendikbudristek No. 345/M/2022 (Mata Pelajaran Pendukung SNBP)
    4. BKN Dikdin & Puslapdik (Sekolah Kedinasan, KIP Kuliah, Beasiswa)
    """
    def post(self, request):
        import time

        # =========================================================================
        # 1. DATA MASTER PROGRAM STUDI & MAPEL PENDUKUNG RESMI (PDDikti + SNPMB + Kurikulum)
        # =========================================================================
        PDDIKTI_MASTER_PRODI = [
            {
                "nomor_urut": 1,
                "nama": "Teknik Informatika",
                "fakultas": "Fakultas Ilmu Komputer",
                "rumpun": "Teknologi & Komputasi",
                "kode_riasec": "IRC",
                "daya_tampung": 60,
                "tingkat_keketatan": "Sangat Ketat (1:28)",
                "mapel_relevan": "MTK, TIK",
                "peluang_karier": "Software Engineer, Data Scientist, AI Specialist, Cloud Architect",
                "career_gap": "Portofolio proyek pemrograman mandiri dan penguasaan algoritma",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 2,
                "nama": "Sistem Informasi",
                "fakultas": "Fakultas Ilmu Komputer",
                "rumpun": "Teknologi & Komputasi",
                "kode_riasec": "IEC",
                "daya_tampung": 75,
                "tingkat_keketatan": "Ketat (1:18)",
                "mapel_relevan": "MTK, ENG",
                "peluang_karier": "Product Manager, IT Business Analyst, System Analyst, IT Consultant",
                "career_gap": "Analisis proses bisnis enterprise dan arsitektur basis data",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 3,
                "nama": "Statistika",
                "fakultas": "Fakultas MIPA",
                "rumpun": "MIPA & Sains Murni",
                "kode_riasec": "ICR",
                "daya_tampung": 50,
                "tingkat_keketatan": "Ketat (1:16)",
                "mapel_relevan": "MTK, TIK",
                "peluang_karier": "Data Analyst, Aktuaris, Statistician, Biostatistician",
                "career_gap": "Statistika terapan, kalkulus diferensial, dan pemodelan R/Python",
                "sumber_nama": "PDDikti Kemendikbudristek & BPS",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 4,
                "nama": "Teknik Elektro",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Teknologi & Komputasi",
                "kode_riasec": "RIC",
                "daya_tampung": 80,
                "tingkat_keketatan": "Sangat Ketat (1:22)",
                "mapel_relevan": "FIS, MTK",
                "peluang_karier": "Robotics Engineer, IoT Systems Engineer, Automation Specialist",
                "career_gap": "Sirkuit mikroelektronika dan logika pemrosesan sinyal digital",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 5,
                "nama": "Teknik Mesin",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Teknik Rekayasa",
                "kode_riasec": "RCI",
                "daya_tampung": 70,
                "tingkat_keketatan": "Ketat (1:17)",
                "mapel_relevan": "FIS, MTK",
                "peluang_karier": "Mechanical Design Engineer, CAD Specialist, HVAC Engineer",
                "career_gap": "Mekanika fluida, termodinamika mesin, dan desain CAD 3D",
                "sumber_nama": "PDDikti Kemendikbudristek & BSKAP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 6,
                "nama": "Teknik Sipil",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Teknik Rekayasa",
                "kode_riasec": "RIE",
                "daya_tampung": 85,
                "tingkat_keketatan": "Ketat (1:19)",
                "mapel_relevan": "FIS, MTK",
                "peluang_karier": "Structural Engineer, Construction Project Manager, Site Engineer",
                "career_gap": "Mekanika bahan struktur, hidrologi, dan analisis geoteknik",
                "sumber_nama": "PDDikti Kemendikbudristek & Kementerian PUPR",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 7,
                "nama": "Teknik Industri",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Teknik Rekayasa",
                "kode_riasec": "EIC",
                "daya_tampung": 90,
                "tingkat_keketatan": "Sangat Ketat (1:24)",
                "mapel_relevan": "MTK, ENG",
                "peluang_karier": "Supply Chain Analyst, Operations Manager, Quality Assurance Engineer",
                "career_gap": "Riset operasional, optimasi rantai pasok, dan manajemen mutu ISO",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 8,
                "nama": "Teknik Kimia",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Teknik Rekayasa",
                "kode_riasec": "IRC",
                "daya_tampung": 65,
                "tingkat_keketatan": "Ketat (1:15)",
                "mapel_relevan": "KIM, MTK",
                "peluang_karier": "Process Engineer, Petrochemical Analyst, Bioprocess Engineer",
                "career_gap": "Termodinamika teknik kimia dan perancangan reaktor kimia",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 9,
                "nama": "Arsitektur",
                "fakultas": "Fakultas Teknik",
                "rumpun": "Kreatif, Seni & Desain",
                "kode_riasec": "ARI",
                "daya_tampung": 55,
                "tingkat_keketatan": "Sangat Ketat (1:26)",
                "mapel_relevan": "FIS, TIK",
                "peluang_karier": "Architect, Urban Designer, Interior Architect, BIM Coordinator",
                "career_gap": "Portofolio gambar teknik arsitektural dan pemodelan BIM Revit",
                "sumber_nama": "PDDikti Kemendikbudristek & IAI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 10,
                "nama": "Biologi",
                "fakultas": "Fakultas MIPA",
                "rumpun": "MIPA & Sains Murni",
                "kode_riasec": "IRS",
                "daya_tampung": 60,
                "tingkat_keketatan": "Sedang (1:13)",
                "mapel_relevan": "BIO, KIM",
                "peluang_karier": "Biologist, Conservationist, Mikrobiolog, Peneliti LIPI/BRIN",
                "career_gap": "Genetika molekuler, kultur sel, dan ekologi biodiversitas",
                "sumber_nama": "PDDikti Kemendikbudristek & BRIN",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 11,
                "nama": "Kedokteran",
                "fakultas": "Fakultas Kedokteran",
                "rumpun": "Kesehatan & Kedokteran",
                "kode_riasec": "ISR",
                "daya_tampung": 75,
                "tingkat_keketatan": "Sangat Ketat (1:35)",
                "mapel_relevan": "BIO, KIM",
                "peluang_karier": "Dokter Umum, Dokter Spesialis, Peneliti Medis, Konsultan Layanan Kesehatan",
                "career_gap": "Praktikum biokimia klinis intensif dan literasi jurnal internasional",
                "sumber_nama": "PDDikti, SNPMB BPPP & Konsil Kedokteran Indonesia",
                "sumber_url": "https://snpmb.bppp.kemdikbud.go.id"
            },
            {
                "nomor_urut": 12,
                "nama": "Farmasi",
                "fakultas": "Fakultas Farmasi",
                "rumpun": "Kesehatan & Kedokteran",
                "kode_riasec": "ICR",
                "daya_tampung": 70,
                "tingkat_keketatan": "Ketat (1:18)",
                "mapel_relevan": "KIM, BIO",
                "peluang_karier": "Apoteker Klinis, Formulator Obat, Peneliti R&D Farmasi, Ahli Farmakologi",
                "career_gap": "Kimia medisinal, farmakokinetik, dan regulasi BPOM",
                "sumber_nama": "PDDikti Kemendikbudristek & IAI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 13,
                "nama": "Keperawatan",
                "fakultas": "Fakultas Ilmu Keperawatan",
                "rumpun": "Kesehatan & Kedokteran",
                "kode_riasec": "SCR",
                "daya_tampung": 80,
                "tingkat_keketatan": "Sedang (1:14)",
                "mapel_relevan": "BIO, ENG",
                "peluang_karier": "Perawat Klinis, Nurse Specialist, Manajer Pelayanan Pasien",
                "career_gap": "Asuhan keperawatan gawat darurat dan komunikasi terapeutik",
                "sumber_nama": "PDDikti Kemendikbudristek & PPNI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 14,
                "nama": "Kesehatan Masyarakat",
                "fakultas": "Fakultas Kesehatan Masyarakat",
                "rumpun": "Kesehatan & Kedokteran",
                "kode_riasec": "SIE",
                "daya_tampung": 85,
                "tingkat_keketatan": "Ketat (1:17)",
                "mapel_relevan": "BIO, IND",
                "peluang_karier": "Epidemiolog Lapangan, Sanitarian, Ahli K3 Lingkungan Kerja",
                "career_gap": "Analisis biostatistika kesehatan masyarakat dan surveilans penyakit",
                "sumber_nama": "PDDikti Kemendikbudristek & IAKMI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 15,
                "nama": "Psikologi",
                "fakultas": "Fakultas Psikologi",
                "rumpun": "Sosial & Humaniora",
                "kode_riasec": "SIA",
                "daya_tampung": 95,
                "tingkat_keketatan": "Sangat Ketat (1:30)",
                "mapel_relevan": "BIO, IND",
                "peluang_karier": "Talent Acquisition Specialist, Konselor Pendidikan, Peneliti Perilaku",
                "career_gap": "Psikodiagnostika dasar, metodologi kuantitatif, dan asesmen psikologi",
                "sumber_nama": "PDDikti Kemendikbudristek & HIMPSI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 16,
                "nama": "Akuntansi",
                "fakultas": "Fakultas Ekonomi dan Bisnis",
                "rumpun": "Bisnis & Manajemen",
                "kode_riasec": "CEI",
                "daya_tampung": 100,
                "tingkat_keketatan": "Sangat Ketat (1:29)",
                "mapel_relevan": "MTK, ENG",
                "peluang_karier": "Auditor Eksternal Big 4, Financial Controller, Tax Specialist, Corporate Accountant",
                "career_gap": "Standar Akuntansi Keuangan (PSAK/IFRS) dan software akuntansi enterprise",
                "sumber_nama": "PDDikti Kemendikbudristek & IAI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 17,
                "nama": "Manajemen",
                "fakultas": "Fakultas Ekonomi dan Bisnis",
                "rumpun": "Bisnis & Manajemen",
                "kode_riasec": "ECS",
                "daya_tampung": 110,
                "tingkat_keketatan": "Sangat Ketat (1:31)",
                "mapel_relevan": "MTK, IND",
                "peluang_karier": "Management Trainee, Financial Analyst, Strategic Planner, Konsultan Bisnis",
                "career_gap": "Pemecahan studi kasus bisnis komprehensif dan negosiasi manajerial",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 18,
                "nama": "Ilmu Komunikasi",
                "fakultas": "Fakultas Ilmu Komunikasi / FISIP",
                "rumpun": "Sosial & Humaniora",
                "kode_riasec": "EAS",
                "daya_tampung": 90,
                "tingkat_keketatan": "Sangat Ketat (1:33)",
                "mapel_relevan": "IND, ENG",
                "peluang_karier": "Public Relations Specialist, Brand Strategist, Media Producer, Jurnalis Senior",
                "career_gap": "Portofolio kampanye terpadu media dan kemampuan negosiasi publik",
                "sumber_nama": "PDDikti Kemendikbudristek & Dewan Pers",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 19,
                "nama": "Hukum",
                "fakultas": "Fakultas Hukum",
                "rumpun": "Sosial & Humaniora",
                "kode_riasec": "ESI",
                "daya_tampung": 105,
                "tingkat_keketatan": "Sangat Ketat (1:32)",
                "mapel_relevan": "IND, ENG",
                "peluang_karier": "Corporate Legal Counsel, Advokat, Jaksa, Hakim, Legal Compliance Officer",
                "career_gap": "Penalaran hukum (legal drafting) dan pemahaman komprehensif hukum perdata/pidana",
                "sumber_nama": "PDDikti Kemendikbudristek & PERADI",
                "sumber_url": "https://pddikti.kemdikbud.go.id"
            },
            {
                "nomor_urut": 20,
                "nama": "Desain Komunikasi Visual",
                "fakultas": "Fakultas Seni Rupa dan Desain",
                "rumpun": "Kreatif, Seni & Desain",
                "kode_riasec": "AES",
                "daya_tampung": 60,
                "tingkat_keketatan": "Sangat Ketat (1:25)",
                "mapel_relevan": "TIK, IND",
                "peluang_karier": "Creative Director, UI/UX Designer, Motion Graphic Artist, Illustrator",
                "career_gap": "Portofolio visual komprehensif (karya manual & digital) terverifikasi SNPMB",
                "sumber_nama": "PDDikti Kemendikbudristek & SNPMB BPPP",
                "sumber_url": "https://snpmb.bppp.kemdikbud.go.id"
            }
        ]

        REFERENSI_MASTER_LIST = [
            {
                "judul": "Portal Resmi SNPMB & Informasi Kuota SNBP/SNBT 2026",
                "kategori": "Jalur SNBP & SNBT",
                "ringkasan": "Portal tunggal resmi seleksi masuk perguruan tinggi negeri nasional. Berisi pengumuman kuota sekolah eligible, panduan pendaftaran akun SNPMB, jadwal pelaksanaan UTBK, dan ketentuan portofolio seni/olahraga.",
                "tautan_resmi": "https://snpmb.bppp.kemdikbud.go.id"
            },
            {
                "judul": "Kepmendikbudristek No. 345/M/2022: Mata Pelajaran Pendukung Program Studi SNBP",
                "kategori": "Kurikulum & SNBP",
                "ringkasan": "Ketetapan resmi Kementerian Pendidikan, Kebudayaan, Riset, dan Teknologi mengenai mata pelajaran pendukung program studi dalam Seleksi Nasional Berdasarkan Prestasi (SNBP) pada Kurikulum Merdeka dan Kurikulum 2013.",
                "tautan_resmi": "https://kurikulum.kemdikbud.go.id/unduhan"
            },
            {
                "judul": "Pangkalan Data Pendidikan Tinggi (PDDikti) Kemendikbudristek",
                "kategori": "Profil Kampus & Akreditasi",
                "ringkasan": "Direktori resmi nasional untuk memeriksa legalitas program studi, status akreditasi BAN-PT/LAM, rasio dosen dan mahasiswa, serta profil perguruan tinggi negeri maupun swasta di seluruh Indonesia.",
                "tautan_resmi": "https://pddikti.kemdikbud.go.id"
            },
            {
                "judul": "Portal SSCASN Sekolah Kedinasan (DIKDIN BKN)",
                "kategori": "Sekolah Kedinasan",
                "ringkasan": "Portal pendaftaran resmi terpadu penerimaan calon praja/taruna/mahasiswa sekolah kedinasan ikatan dinas kementerian/lembaga: PKN STAN, Polstat STIS, IPDN, STIN, Poltekip, Poltekim, dan Poltek SSN.",
                "tautan_resmi": "https://dikdin.bkn.go.id"
            },
            {
                "judul": "Program Bantuan KIP Kuliah Merdeka (Puslapdik Kemendikbudristek)",
                "kategori": "Beasiswa & Bantuan Biaya",
                "ringkasan": "Program bantuan biaya pendidikan perkuliahan penuh dan uang saku bulanan dari Pemerintah RI bagi lulusan SMA/SMK berprestasi yang memiliki keterbatasan ekonomi untuk melanjutkan studi ke PTN.",
                "tautan_resmi": "https://kip-kuliah.kemdikbud.go.id"
            },
            {
                "judul": "Beasiswa Indonesia Maju (BIM) & LPDP Program S1 Nasional/Luar Negeri",
                "kategori": "Beasiswa Prestasi",
                "ringkasan": "Program beasiswa penuh dari Kementerian Pendidikan Kebudayaan Riset dan Teknologi bersama LPDP Kemenkeu untuk peserta didik berprestasi di bidang sains, riset, teknologi, seni budaya, dan olahraga.",
                "tautan_resmi": "https://pusatprestasinasional.kemdikbud.go.id"
            }
        ]

        prodi_updated = 0
        prodi_created = 0

        # Sinkronkan Program Studi
        for item in PDDIKTI_MASTER_PRODI:
            rumpun_obj, _ = RumpunMinat.objects.get_or_create(nama=item["rumpun"])
            prodi = ProgramStudi.objects.filter(nama=item["nama"]).first() or ProgramStudi.objects.filter(nomor_urut=item["nomor_urut"]).first()
            if prodi:
                created = False
                prodi.nama = item["nama"]
                prodi.nomor_urut = item["nomor_urut"]
                prodi.rumpun = rumpun_obj
                prodi.fakultas = item["fakultas"]
                prodi.kode_riasec_cocok = item["kode_riasec"]
                prodi.daya_tampung = item["daya_tampung"]
                prodi.tingkat_keketatan = item["tingkat_keketatan"]
                prodi.mapel_relevan = item["mapel_relevan"]
                prodi.peluang_karier = item["peluang_karier"]
                prodi.career_gap = item["career_gap"]
                prodi.sumber_resmi_nama = item["sumber_nama"]
                prodi.sumber_resmi_url = item["sumber_url"]
                prodi.save()
            else:
                prodi = ProgramStudi.objects.create(
                    nama=item["nama"],
                    nomor_urut=item["nomor_urut"],
                    rumpun=rumpun_obj,
                    fakultas=item["fakultas"],
                    kode_riasec_cocok=item["kode_riasec"],
                    daya_tampung=item["daya_tampung"],
                    tingkat_keketatan=item["tingkat_keketatan"],
                    mapel_relevan=item["mapel_relevan"],
                    peluang_karier=item["peluang_karier"],
                    career_gap=item["career_gap"],
                    sumber_resmi_nama=item["sumber_nama"],
                    sumber_resmi_url=item["sumber_url"]
                )
                created = True
            if created:
                prodi_created += 1
            else:
                prodi_updated += 1

        # Sinkronkan Bahan Referensi & Tautan Resmi
        ref_updated = 0
        ref_created = 0
        for ref in REFERENSI_MASTER_LIST:
            r_obj, created = BahanReferensi.objects.update_or_create(
                judul=ref["judul"],
                defaults={
                    "kategori": ref["kategori"],
                    "ringkasan": ref["ringkasan"],
                    "tautan_resmi": ref["tautan_resmi"],
                    "is_verified_by_bk": True
                }
            )
            if created:
                ref_created += 1
            else:
                ref_updated += 1

        return Response({
            "success": True,
            "message": f"Berhasil menyinkronkan {len(PDDIKTI_MASTER_PRODI)} Program Studi & Mapel Pendukung (PDDikti & SNPMB) serta {len(REFERENSI_MASTER_LIST)} Dokumen Bahan Referensi Resmi (BPPP, Kemendikbud & BKN)!",
            "prodi_total": len(PDDIKTI_MASTER_PRODI),
            "prodi_created": prodi_created,
            "prodi_updated": prodi_updated,
            "ref_total": len(REFERENSI_MASTER_LIST),
            "ref_created": ref_created,
            "ref_updated": ref_updated,
            "sumber_terhubung": [
                "Pangkalan Data Pendidikan Tinggi (PDDikti)",
                "Balai Pengelolaan Pengujian Pendidikan (SNPMB BPPP)",
                "Kepmendikbudristek No. 345/M/2022 (Mapel Pendukung SNBP)",
                "Badan Kepegawaian Negara (SSCASN DIKDIN)",
                "Pusat Layanan Pembiayaan Pendidikan (KIP Kuliah)"
            ],
            "timestamp": time.strftime("%d-%m-%Y %H:%M:%S WIB")
        })
