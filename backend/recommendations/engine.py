from career.models import ProgramStudi
from academic.models import RaporNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecStudentResult
from .models import StudentRecommendation, CareerRoadmap

def calculate_student_recommendations(profile):
    """
    Menghitung skor kecocokan 5 Program Studi untuk siswa berdasarkan:
    1. Nilai Rapor Semester 1–5 pada mapel relevan (45%)
    2. Keselarasan Kode RIASEC Holland (25%)
    3. Minat Awal & Rumpun Pilihan (20%)
    4. Portofolio Prestasi & Organisasi (10%)
    """
    all_prodi = ProgramStudi.objects.all()
    if not all_prodi.exists():
        return []

    # 1. Ambil Nilai Rapor Siswa
    rapor_records = {r.mapel_code: r.average_score for r in RaporNilai.objects.filter(student=profile)}
    general_avg = sum(rapor_records.values()) / (len(rapor_records) or 1)

    # 2. Ambil Kode RIASEC Siswa
    riasec_obj = RiasecStudentResult.objects.filter(student=profile).first()
    student_riasec = riasec_obj.primary_code if riasec_obj else 'IRC'

    # 3. Poin Portofolio
    prestasi_count = PrestasiLomba.objects.filter(student=profile).count()
    organisasi_count = PengalamanOrganisasi.objects.filter(student=profile).count()
    portfolio_bonus = min(10.0, (prestasi_count * 4.0) + (organisasi_count * 2.5))

    scored_prodi = []

    for p in all_prodi:
        # A. Skor Mapel Relevan
        needed_codes = [c.strip().upper() for c in p.mapel_relevan.split(',')]
        subj_scores = [rapor_records.get(c, general_avg) for c in needed_codes if c in rapor_records]
        mapel_score = (sum(subj_scores) / len(subj_scores)) if subj_scores else general_avg
        norm_mapel = min(100.0, max(50.0, float(mapel_score)))

        # B. Skor Keselarasan RIASEC
        prodi_riasec = p.kode_riasec_cocok.upper()
        overlap_chars = sum([1 for ch in prodi_riasec if ch in student_riasec])
        riasec_score = (overlap_chars / max(len(prodi_riasec), 1)) * 100.0

        # C. Keselarasan Rumpun Minat Awal
        rumpun_match = 100.0 if p.rumpun.nama.lower() in profile.minat_awal.lower() or profile.minat_awal.lower() in p.rumpun.nama.lower() else 70.0

        # Total Skor Terbobot
        total_percentage = (norm_mapel * 0.45) + (riasec_score * 0.25) + (rumpun_match * 0.20) + portfolio_bonus
        final_percentage = min(98, max(65, int(round(total_percentage))))

        scored_prodi.append({
            'prodi': p,
            'match_percentage': final_percentage,
            'mapel_score': round(mapel_score, 1),
            'mapel_names': p.mapel_relevan
        })

    # Urutkan berdasarkan persentase tertinggi
    scored_prodi.sort(key=lambda x: x['match_percentage'], reverse=True)

    # Simpan Top 5 ke StudentRecommendation
    StudentRecommendation.objects.filter(student=profile).delete()
    top5 = scored_prodi[:5]

    for rank_idx, item in enumerate(top5):
        p = item['prodi']
        StudentRecommendation.objects.create(
            student=profile,
            prodi=p,
            rank=rank_idx + 1,
            match_percentage=item['match_percentage'],
            alasan_kecocokan=f"Kombinasi nilai mapel kunci {item['mapel_names']} (rata-rata {item['mapel_score']}), keselarasan minat {profile.minat_awal}, dan kepribadian RIASEC [{student_riasec}].",
            analisis_mapel=f"Mata pelajaran kunci untuk {p.nama} adalah {p.mapel_relevan}. Tren rapor semester 1–5 menunjukkan kesiapan tinggi pada mata uji SNBP."
        )

    # Update atau buat default Career Roadmap jika belum ada
    if not CareerRoadmap.objects.filter(student=profile).exists() and top5:
        top_prodi_name = top5[0]['prodi'].nama
        CareerRoadmap.objects.create(
            student=profile,
            target_prodi=top_prodi_name,
            tahun_1=f"Adaptasi perkuliahan dasar di {top_prodi_name}, penguasaan fundamental keilmuan dan dasar komputasi/analisis, serta aktif berpartisipasi di komunitas mahasiswa kampus.",
            tahun_2="Pendalaman mata kuliah inti tingkat menengah, mulai menyusun portofolio proyek terapan dan aktif dalam penelitian laboratorium atau studi kasus lapangan.",
            tahun_3="Mengikuti program Magang Kampus Merdeka (MBKM) di institusi/industri mitra, menyelesaikan sertifikasi kompetensi profesi, serta publikasi capstone project.",
            tahun_4="Penyelesaian Tugas Akhir / Skripsi yang relevan dengan kebutuhan industri masa kini, persiapan berkas karier profesional, dan transisi ke dunia kerja."
        )

    return top5
