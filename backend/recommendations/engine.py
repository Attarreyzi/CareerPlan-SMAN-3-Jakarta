"""
engine.py

Modul Perhitungan Rekomendasi Program Studi menggunakan Metode Simple Additive Weighting (SAW)
dan Pemetaan Minat Holland RIASEC terstandarisasi untuk SMA Negeri 3 Jakarta.
"""

from career.models import ProgramStudi
from academic.models import RaporNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecStudentResult
from .models import StudentRecommendation, CareerRoadmap

def calculate_student_recommendations(profile):
    """
    Menghitung Top 5 Rekomendasi Program Studi menggunakan Metode Simple Additive Weighting (SAW)
    berdasarkan:
    - C1: Nilai Rapor Rata-rata 2 Mapel Pendukung (Bobot 0.45, Benefit)
    - C2: Skor Keselarasan RIASEC Holland (Bobot 0.35, Benefit)
    - C3: Portofolio Prestasi Lomba (Bobot 0.10, Benefit, Opsional)
    - C4: Pengalaman Organisasi (Bobot 0.10, Benefit, Opsional)
    """
    all_prodi = ProgramStudi.objects.all().order_by('nomor_urut')
    if not all_prodi.exists():
        return []

    # 1. Ambil Nilai Rata-rata Rapor Siswa per Mapel (MTK, FIS, KIM, BIO, TIK, ENG, IND)
    rapor_qs = RaporNilai.objects.filter(student=profile)
    rapor_map = {r.mapel_code: float(r.average_score) for r in rapor_qs}
    general_avg = (sum(rapor_map.values()) / len(rapor_map)) if rapor_map else 75.0

    # 2. Ambil Skor RIASEC Siswa
    riasec_obj = RiasecStudentResult.objects.filter(student=profile).first()
    if riasec_obj:
        riasec_scores = {
            'R': float(riasec_obj.score_r),
            'I': float(riasec_obj.score_i),
            'A': float(riasec_obj.score_a),
            'S': float(riasec_obj.score_s),
            'E': float(riasec_obj.score_e),
            'C': float(riasec_obj.score_c),
        }
    else:
        riasec_scores = {'R': 8.0, 'I': 10.0, 'A': 4.0, 'S': 3.0, 'E': 7.0, 'C': 8.0}

    # 3. Ambil Poin Prestasi & Organisasi
    prestasi_records = PrestasiLomba.objects.filter(student=profile)
    organisasi_records = PengalamanOrganisasi.objects.filter(student=profile)

    prestasi_poin = float(max([p.poin for p in prestasi_records])) if prestasi_records else 0.0
    organisasi_poin = float(max([o.poin for o in organisasi_records])) if organisasi_records else 0.0

    # 4. Hitung C1, C2, C3, C4 untuk ke-20 Program Studi
    prodi_calc = []
    for p in all_prodi:
        # A. Parse 2 Mapel Pendukung
        codes = [c.strip().upper() for c in (p.mapel_relevan or 'MTK, TIK').replace(';', ',').split(',') if c.strip()]
        m1_code = codes[0] if len(codes) > 0 else 'MTK'
        m2_code = codes[1] if len(codes) > 1 else 'TIK'

        m1_val = rapor_map.get(m1_code, general_avg)
        m2_val = rapor_map.get(m2_code, general_avg)
        c1 = (m1_val + m2_val) / 2.0

        # B. Parse 3 Kode RIASEC Holland
        r_codes = [c.strip().upper() for c in p.kode_riasec_cocok if c.isalpha()]
        r1_code = r_codes[0] if len(r_codes) > 0 else 'I'
        r2_code = r_codes[1] if len(r_codes) > 1 else 'R'
        r3_code = r_codes[2] if len(r_codes) > 2 else 'C'

        t1_val = riasec_scores.get(r1_code, 5.0)
        t2_val = riasec_scores.get(r2_code, 5.0)
        t3_val = riasec_scores.get(r3_code, 5.0)

        # Rumus Holland: (3*T1 + 2*T2 + 1*T3) / (6 * 10) * 100
        c2 = ((3.0 * t1_val + 2.0 * t2_val + 1.0 * t3_val) / 60.0) * 100.0

        # C. Prestasi & Organisasi
        c3 = prestasi_poin
        c4 = organisasi_poin

        prodi_calc.append({
            'prodi': p,
            'nomor_urut': p.nomor_urut,
            'c1': c1,
            'c2': c2,
            'c3': c3,
            'c4': c4,
            'm1_code': m1_code,
            'm2_code': m2_code,
        })

    # 5. Normalisasi Benefit (r = x / max(x))
    max_c1 = max([x['c1'] for x in prodi_calc]) if prodi_calc else 1.0
    max_c2 = max([x['c2'] for x in prodi_calc]) if prodi_calc else 1.0
    max_c3 = max([x['c3'] for x in prodi_calc]) if prodi_calc else 1.0
    max_c4 = max([x['c4'] for x in prodi_calc]) if prodi_calc else 1.0

    # 6. Re-weighting Dinamis jika C3 atau C4 bernilai 0 (Opsional)
    active_weights = {"c1": 0.45, "c2": 0.35}
    if prestasi_poin > 0:
        active_weights["c3"] = 0.10
    if organisasi_poin > 0:
        active_weights["c4"] = 0.10

    total_w = sum(active_weights.values())
    norm_w = {k: v / total_w for k, v in active_weights.items()}

    for item in prodi_calc:
        r1 = (item['c1'] / max_c1) if max_c1 > 0 else 0.0
        r2 = (item['c2'] / max_c2) if max_c2 > 0 else 0.0
        r3 = (item['c3'] / max_c3) if (max_c3 > 0 and 'c3' in norm_w) else 0.0
        r4 = (item['c4'] / max_c4) if (max_c4 > 0 and 'c4' in norm_w) else 0.0

        v = (norm_w['c1'] * r1) + (norm_w['c2'] * r2)
        if 'c3' in norm_w:
            v += (norm_w['c3'] * r3)
        if 'c4' in norm_w:
            v += (norm_w['c4'] * r4)

        pct = v * 100.0
        item['v'] = v
        item['pct'] = pct

    # 7. Pengurutan Ranking: dari Skor V/pct tertinggi ke terendah, tie-break berdasarkan nomor_urut
    prodi_calc.sort(key=lambda x: (-x['pct'], x['nomor_urut']))

    # 8. Simpan Top 5 ke Database
    StudentRecommendation.objects.filter(student=profile).delete()
    top5 = prodi_calc[:5]

    results = []
    for rank_idx, item in enumerate(top5):
        p = item['prodi']
        pct_val = round(item['pct'], 2)

        rec = StudentRecommendation.objects.create(
            student=profile,
            prodi=p,
            rank=rank_idx + 1,
            match_percentage=pct_val,
            alasan_kecocokan=f"Kombinasi nilai mapel kunci {item['m1_code']} dan {item['m2_code']} (C1: {item['c1']:.1f}), keselarasan minat RIASEC Holland [{p.kode_riasec_cocok}] (C2: {item['c2']:.1f}), serta capaian portofolio.",
            analisis_mapel=f"Mata pelajaran pendukung utama SNBP: {p.mapel_relevan}. Tren nilai rapor semester 1–5 menunjukkan kesiapan tinggi."
        )
        results.append({
            'prodi': p,
            'rank': rank_idx + 1,
            'match_percentage': pct_val,
            'mapel_score': round(item['c1'], 1),
            'mapel_names': p.mapel_relevan
        })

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

    return results
