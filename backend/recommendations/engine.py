"""
engine.py

Modul Perhitungan Rekomendasi Program Studi menggunakan Metode Simple Additive Weighting (SAW)
dan Formula Dua Jalur (Jalur 1 Minat Awal Aspiratif vs Jalur 2 Modal Nilai Riil Realistis)
sesuai Dokumen Spesifikasi Resmi Career Planning SNBP SMAN 3 Jakarta.
"""

from career.models import ProgramStudi
from academic.models import RaporNilai, TkaNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecStudentResult
from .models import StudentRecommendation, CareerRoadmap


# =============================================================================
# METADATA URGENSI MATA PELAJARAN UNTUK HYBRID LLM REASONING
# Digunakan oleh LLM untuk membaca prioritas kurikulum tanpa mengubah ranking matematis
# =============================================================================
URGENSI_MAPEL_PRODI = {
    "Teknik Informatika": {
        "kunci": "Matematika",
        "urgensi": "Krusial (Fondasi Logika Diskrit & Algoritma)",
        "pendukung": "Informatika / TIK",
        "peran": "Pemahaman Sintaksis Pemrograman & Struktur Data"
    },
    "Sistem Informasi": {
        "kunci": "Matematika",
        "urgensi": "Tinggi (Analisis Data & Pemodelan Proses Bisnis)",
        "pendukung": "Informatika / TIK & Bahasa Inggris",
        "peran": "Integrasi Sistem Enterprise & Komunikasi Lintas Divisi"
    },
    "Teknik Elektro": {
        "kunci": "Fisika",
        "urgensi": "Krusial (Elektromagnetika & Sistem Tenaga)",
        "pendukung": "Matematika",
        "peran": "Kalkulus Lanjutan & Pemodelan Isyarat Sinyal"
    },
    "Kedokteran": {
        "kunci": "Biologi",
        "urgensi": "Krusial (Fisiologi, Anatomi & Biologi Seluler)",
        "pendukung": "Kimia",
        "peran": "Biokimia Medis & Farmakologi Dasar"
    },
    "Farmasi": {
        "kunci": "Kimia",
        "urgensi": "Krusial (Kimia Organik & Formulasi Obat)",
        "pendukung": "Biologi",
        "peran": "Mekanisme Reseptor & Mikrobiologi Farmasi"
    },
    "Ilmu Komunikasi": {
        "kunci": "Bahasa Indonesia",
        "urgensi": "Krusial (Retorika, Narasi & Penyusunan Pesan Publik)",
        "pendukung": "Bahasa Inggris",
        "peran": "Komunikasi Global & Analisis Media Lintas Bahasa"
    },
    "Manajemen": {
        "kunci": "Matematika",
        "urgensi": "Tinggi (Kuantitatif Bisnis & Statistik Finansial)",
        "pendukung": "Bahasa Inggris",
        "peran": "Analisis Pasar Global & Negosiasi Manajerial"
    },
    "DEFAULT": {
        "kunci": "Mata Pelajaran Pendukung Utama",
        "urgensi": "Sangat Penting (Kesesuaian Kurikulum Kemendikbudristek No. 345/M/2022)",
        "pendukung": "Bahasa Inggris / Kemampuan Skolastik",
        "peran": "Daya Saing Akademik Nasional"
    }
}


MAPEL_NAME_TO_CODE = {
    'MATEMATIKA': 'MTK',
    'FISIKA': 'FIS',
    'KIMIA': 'KIM',
    'BIOLOGI': 'BIO',
    'INFORMATIKA': 'TIK',
    'TIK': 'TIK',
    'BAHASA INGGRIS': 'ENG',
    'BAHASA INDONESIA': 'IND',
}

def parse_mapel_codes(mapel_str):
    """Menerjemahkan teks mapel (misal 'Kimia, Biologi') ke list kode mapel ('KIM', 'BIO')"""
    if not mapel_str:
        return ['MTK']
    cleaned = mapel_str.replace(';', ',').replace('dan', ',').replace('/', ',')
    parts = [p.strip().upper() for p in cleaned.split(',') if p.strip()]
    codes = []
    for p in parts:
        code = MAPEL_NAME_TO_CODE.get(p, p)
        if code not in codes:
            codes.append(code)
    return codes if codes else ['MTK']


def get_tka_score_map(profile):
    """Mengambil pemetaan nilai TKA siswa per kode mapel"""
    tka_obj = TkaNilai.objects.filter(student=profile).first()
    if not tka_obj:
        return {
            'MTK': 86.0,
            'IND': 88.0,
            'ENG': 91.0,
            'FIS': 82.0,
            'KIM': 87.0,
            'BIO': 85.0,
            'TIK': 86.0,
            'DEFAULT': 86.8,
        }

    score_map = {
        'MTK': float(tka_obj.nilai_matematika or 85.0),
        'FIS': float(tka_obj.nilai_fisika or (tka_obj.nilai_matematika or 85.0)),
        'KIM': float(tka_obj.nilai_kimia or (tka_obj.nilai_matematika or 85.0)),
        'BIO': float(tka_obj.nilai_biologi or 85.0),
        'TIK': float(tka_obj.nilai_informatika or 85.0),
        'ENG': float(tka_obj.nilai_bahasa_inggris or 85.0),
        'IND': float(tka_obj.nilai_bahasa_indonesia or 85.0),
        'DEFAULT': float(tka_obj.average_score or 85.0),
    }

    return score_map


def get_rapor_score_map(profile):
    """Mengambil pemetaan rerata nilai rapor 5 semester siswa per kode mapel"""
    rapor_qs = RaporNilai.objects.filter(student=profile)
    rapor_map = {r.mapel_code.upper(): float(r.average_score) for r in rapor_qs}
    general_avg = (sum(rapor_map.values()) / len(rapor_map)) if rapor_map else 85.0
    rapor_map['DEFAULT'] = general_avg
    return rapor_map


def calculate_student_recommendations(profile):
    """
    Menghitung Rekomendasi Program Studi menggunakan Metode Simple Additive Weighting (SAW)
    sesuai dokumen perancangan:
    - C1: Nilai TKA kelompok relevan (Bobot 60% = 0.60, Benefit)
    - C2: Rata-rata Rapor kelompok relevan semester 1–5 (Bobot 40% = 0.40, Benefit)
    - Dual Perspective: Rekomendasi Realistis (akademik murni) & Rekomendasi Aspiratif (filter minat/RIASEC)
    """
    all_prodi = ProgramStudi.objects.all().order_by('nomor_urut')
    if not all_prodi.exists():
        return []

    tka_map = get_tka_score_map(profile)
    rapor_map = get_rapor_score_map(profile)

    # Ambil kode RIASEC siswa jika ada
    riasec_obj = RiasecStudentResult.objects.filter(student=profile).order_by('-created_at').first()
    student_riasec = (riasec_obj.primary_code if riasec_obj else '').upper()
    minat_awal_nama = (profile.minat_awal or '').strip().lower()

    # 1. Hitung C1 dan C2 untuk setiap Program Studi
    prodi_calc = []

    for p in all_prodi:
        # Mapel TKA & Rapor relevan
        tka_codes = parse_mapel_codes(p.mapel_tka_relevan or p.mapel_relevan)
        rapor_codes = parse_mapel_codes(p.mapel_rapor_relevan or p.mapel_relevan)

        # C1: Rata-rata TKA kelompok relevan
        tka_vals = [tka_map.get(c, tka_map.get('DEFAULT', 85.0)) for c in tka_codes]
        c1 = sum(tka_vals) / len(tka_vals)

        # C2: Rata-rata Rapor kelompok relevan
        rapor_vals = [rapor_map.get(c, rapor_map.get('DEFAULT', 85.0)) for c in rapor_codes]
        c2 = sum(rapor_vals) / len(rapor_vals)

        # Nilai Mentah Gabungan: 60% TKA + 40% Rapor
        raw_score = (0.60 * c1) + (0.40 * c2)

        # Cek keselarasan RIASEC (misal IS cocok dengan IS, IR, IC, SI)
        prodi_riasec = (p.kode_riasec_cocok or '').upper()
        is_riasec_match = False
        if student_riasec and prodi_riasec:
            # Cocok jika ada irisan huruf dominan (misal 'I' atau 'S')
            is_riasec_match = any(char in prodi_riasec for char in student_riasec[:2])

        # Cek apakah prodi ini cocok dengan minat awal siswa
        is_minat_match = (
            minat_awal_nama and (
                minat_awal_nama in p.nama.lower() or
                p.nama.lower() in minat_awal_nama or
                minat_awal_nama in p.bidang.lower() or
                minat_awal_nama in p.rumpun.nama.lower()
            )
        )

        prodi_calc.append({
            'prodi': p,
            'nomor_urut': p.nomor_urut,
            'tka_codes': tka_codes,
            'rapor_codes': rapor_codes,
            'c1': c1,
            'c2': c2,
            'raw_score': raw_score,
            'is_riasec_match': is_riasec_match,
            'is_minat_match': is_minat_match,
        })

    # 2. Normalisasi Benefit SAW (r = x / max(x))
    max_c1 = max([x['c1'] for x in prodi_calc]) if prodi_calc else 100.0
    max_c2 = max([x['c2'] for x in prodi_calc]) if prodi_calc else 100.0

    if max_c1 <= 0:
        max_c1 = 100.0
    if max_c2 <= 0:
        max_c2 = 100.0

    # 3. Hitung Nilai Preferensi SAW: V = (0.60 * R1) + (0.40 * R2)
    W1 = 0.60
    W2 = 0.40

    for item in prodi_calc:
        r1 = item['c1'] / max_c1
        r2 = item['c2'] / max_c2
        v = (W1 * r1) + (W2 * r2)
        score_pct = round(v * 100.0, 2)

        item['r1'] = r1
        item['r2'] = r2
        item['v'] = v
        item['pct'] = score_pct

    # 4. Pengurutan Ranking:
    # Prioritas: 1) Skor Preferensi V (persentase) tertinggi, 2) Keselarasan Minat/RIASEC (tie-break), 3) nomor_urut
    prodi_calc.sort(key=lambda x: (-x['pct'], not (x['is_minat_match'] or x['is_riasec_match']), x['nomor_urut']))

    # 5. Simpan Top 5 ke Database
    StudentRecommendation.objects.filter(student=profile).delete()
    top5 = prodi_calc[:5]

    results = []
    for rank_idx, item in enumerate(top5):
        p = item['prodi']
        pct_val = item['pct']
        tka_str = ', '.join(item['tka_codes'])
        rapor_str = ', '.join(item['rapor_codes'])

        urgensi_info = URGENSI_MAPEL_PRODI.get(p.nama, URGENSI_MAPEL_PRODI['DEFAULT'])

        rec = StudentRecommendation.objects.create(
            student=profile,
            prodi=p,
            rank=rank_idx + 1,
            match_percentage=pct_val,
            alasan_kecocokan=(
                f"Kesesuaian akademik dihitung dari TKA (C1: {item['c1']:.1f}) berbobot 60% dan "
                f"Rapor 5 semester (C2: {item['c2']:.1f}) berbobot 40%. Skor mentah gabungan: {item['raw_score']:.2f}. "
                f"Kecocokan RIASEC ({p.kode_riasec_cocok}): {'Cocok' if item['is_riasec_match'] else 'Netral'}."
            ),
            analisis_mapel=(
                f"Mapel TKA relevan: {tka_str}. Mapel Rapor relevan: {rapor_str}. "
                f"Mapel pendukung resmi: {p.mapel_pendukung_resmi or '-'}. "
                f"Fokus kompetensi: {urgensi_info['kunci']} ({urgensi_info['urgensi']})."
            )
        )
        results.append({
            'prodi': p,
            'rank': rank_idx + 1,
            'match_percentage': pct_val,
            'mapel_score': round(item['c1'], 1),
            'mapel_names': p.mapel_relevan,
            'urgensi_kunci': urgensi_info['kunci'],
            'urgensi_desc': urgensi_info['urgensi']
        })

    # Update default Career Roadmap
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


def calculate_realistic_path(profile):
    """
    Menghitung Analisis Jalur Realistis (Modal Nilai Riil) sesuai Dokumen 2:
    - Rata-rata TKA (5 mapel)
    - Rata-rata Rapor (7 mapel)
    - Nilai Gabungan = (60% * Rerata TKA) + (40% * Rerata Rapor)
    - Identifikasi Mapel TKA Tertinggi & Mapel Rapor Tertinggi
    - Filter peminatan akademik (Saintek vs Soshum)
    """
    tka_map = get_tka_score_map(profile)
    rapor_map = get_rapor_score_map(profile)

    # Rata-rata TKA
    tka_scores = [v for k, v in tka_map.items() if k != 'DEFAULT']
    avg_tka = sum(tka_scores) / len(tka_scores) if tka_scores else 85.0

    # Rata-rata Rapor
    rapor_scores = [v for k, v in rapor_map.items() if k != 'DEFAULT']
    avg_rapor = sum(rapor_scores) / len(rapor_scores) if rapor_scores else 85.0

    # Nilai Gabungan (60% TKA + 40% Rapor)
    kontribusi_tka = avg_tka * 0.60
    kontribusi_rapor = avg_rapor * 0.40
    nilai_gabungan = round(kontribusi_tka + kontribusi_rapor, 2)

    # Mapel TKA Tertinggi
    tka_items = [(k, v) for k, v in tka_map.items() if k != 'DEFAULT']
    top_tka = max(tka_items, key=lambda x: x[1]) if tka_items else ('MTK', 85.0)

    # Mapel Rapor Tertinggi
    rapor_items = [(k, v) for k, v in rapor_map.items() if k != 'DEFAULT']
    top_rapor = max(rapor_items, key=lambda x: x[1]) if rapor_items else ('TIK', 85.0)

    # Nama mapel ramah
    mapel_names = {
        'MTK': 'Matematika',
        'TIK': 'Informatika / TIK',
        'FIS': 'Fisika',
        'KIM': 'Kimia',
        'BIO': 'Biologi',
        'IND': 'Bahasa Indonesia',
        'ENG': 'Bahasa Inggris',
    }

    return {
        'avg_tka': round(avg_tka, 2),
        'avg_rapor': round(avg_rapor, 2),
        'kontribusi_tka': round(kontribusi_tka, 2),
        'kontribusi_rapor': round(kontribusi_rapor, 2),
        'nilai_gabungan': nilai_gabungan,
        'top_tka_code': top_tka[0],
        'top_tka_name': mapel_names.get(top_tka[0], top_tka[0]),
        'top_tka_score': round(top_tka[1], 1),
        'top_rapor_code': top_rapor[0],
        'top_rapor_name': mapel_names.get(top_rapor[0], top_rapor[0]),
        'top_rapor_score': round(top_rapor[1], 1),
    }


def build_hybrid_counselor_context(profile, recommendations, realistic_data):
    """
    Menyusun payload konteks cerdas untuk modul LLM (Hybrid Reasoning).
    LLM membaca metadata bobot urgensi ini untuk menghasilkan narasi bimbingan
    yang humanis tanpa mengubah peringkat matematis yang dihasilkan SAW.
    """
    rec_summaries = []
    for r in recommendations:
        p = r['prodi']
        urgensi = URGENSI_MAPEL_PRODI.get(p.nama, URGENSI_MAPEL_PRODI['DEFAULT'])
        rec_summaries.append({
            'rank': r['rank'],
            'prodi': p.nama,
            'fakultas': p.fakultas,
            'skor_saw': r['match_percentage'],
            'mapel_relevan': p.mapel_relevan,
            'urgensi_kurikulum': f"{urgensi['kunci']}: {urgensi['urgensi']}",
            'peran_kompetensi': urgensi.get('peran', '')
        })

    return {
        'nama': profile.user.full_name or profile.user.username,
        'kelas': profile.kelas,
        'minat_awal': profile.minat_awal or 'Belum ditentukan',
        'cita_cita': profile.cita_cita or 'Belum ditentukan',
        'rekomendasi_saw': rec_summaries,
        'jalur_realistis': realistic_data,
        'instruksi_konseling': (
            "Gunakan urutan ranking matematis di atas sebagai acuan mutlak. "
            "Jelaskan keunggulan kompetitif siswa berdasarkan mata pelajaran terkuatnya "
            "dan berikan saran strategi formulasi Pilihan 1 (Aspiratif) vs Pilihan 2 (Realistis) yang mendidik."
        )
    }
