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


def get_tka_score_map(profile):
    """Mengambil pemetaan nilai TKA siswa per kode mapel"""
    tka_obj = TkaNilai.objects.filter(student=profile).first()
    if not tka_obj:
        return {
            'MTK': 86.0,
            'IND': 90.0,
            'ENG': 86.0,
            'TIK': 88.0,
            'FIS': 85.0,
            'KIM': 88.0,
            'BIO': 90.0,
            'DEFAULT': 87.0,
        }

    pilihan_score = float(tka_obj.nilai_mapel_pilihan or 85.0)
    pilihan_nama = (tka_obj.mapel_pilihan_nama or '').upper()

    score_map = {
        'MTK': float(tka_obj.nilai_matematika or 85.0),
        'IND': float(tka_obj.nilai_bahasa_indonesia or 85.0),
        'ENG': float(tka_obj.nilai_bahasa_inggris or 85.0),
        'DEFAULT': float(tka_obj.average_score or 85.0),
    }

    # Asosiasi mapel pilihan TKA
    score_map['TIK'] = pilihan_score if 'INFORMATIKA' in pilihan_nama or 'TIK' in pilihan_nama else 88.0
    score_map['FIS'] = pilihan_score if 'FISIKA' in pilihan_nama else pilihan_score
    score_map['KIM'] = pilihan_score if 'KIMIA' in pilihan_nama else pilihan_score
    score_map['BIO'] = pilihan_score if 'BIOLOGI' in pilihan_nama else pilihan_score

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
    - Unweighted within group: Seluruh mapel dalam kelompok dihitung rata-rata aritmatika murni.
    """
    all_prodi = ProgramStudi.objects.all().order_by('nomor_urut')
    if not all_prodi.exists():
        return []

    tka_map = get_tka_score_map(profile)
    rapor_map = get_rapor_score_map(profile)

    # 1. Hitung C1 dan C2 untuk setiap Program Studi
    prodi_calc = []
    minat_awal_nama = (profile.minat_awal or '').strip().lower()

    for p in all_prodi:
        # Parse mapel relevan resmi (Kepmendikbudristek No. 345/M/2022)
        codes = [c.strip().upper() for c in (p.mapel_relevan or 'MTK, TIK').replace(';', ',').split(',') if c.strip()]
        if not codes:
            codes = ['MTK', 'TIK']

        # C1: Rata-rata TKA kelompok relevan
        tka_vals = [tka_map.get(c, tka_map.get('DEFAULT', 85.0)) for c in codes]
        c1 = sum(tka_vals) / len(tka_vals)

        # C2: Rata-rata Rapor kelompok relevan
        rapor_vals = [rapor_map.get(c, rapor_map.get('DEFAULT', 85.0)) for c in codes]
        c2 = sum(rapor_vals) / len(rapor_vals)

        # Cek apakah prodi ini cocok dengan minat awal siswa (untuk tie-breaker)
        is_minat_match = (
            minat_awal_nama and (
                minat_awal_nama in p.nama.lower() or
                p.nama.lower() in minat_awal_nama or
                minat_awal_nama in p.rumpun.nama.lower()
            )
        )

        prodi_calc.append({
            'prodi': p,
            'nomor_urut': p.nomor_urut,
            'codes': codes,
            'c1': c1,
            'c2': c2,
            'is_minat_match': is_minat_match,
        })

    # 2. Normalisasi Benefit SAW (r = x / max(x))
    # Menggunakan skala perbandingan relatif sesuai simulasi PDF 1
    max_c1 = max([x['c1'] for x in prodi_calc]) if prodi_calc else 100.0
    max_c2 = max([x['c2'] for x in prodi_calc]) if prodi_calc else 100.0

    # Hindari pembagian dengan nol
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
    # Prioritas: 1) Skor Preferensi V (persentase) tertinggi, 2) Keselarasan Minat Awal (tie-break), 3) nomor_urut
    prodi_calc.sort(key=lambda x: (-x['pct'], not x['is_minat_match'], x['nomor_urut']))

    # 5. Simpan Top 5 ke Database
    StudentRecommendation.objects.filter(student=profile).delete()
    top5 = prodi_calc[:5]

    results = []
    for rank_idx, item in enumerate(top5):
        p = item['prodi']
        pct_val = item['pct']
        codes_str = ', '.join(item['codes'])

        urgensi_info = URGENSI_MAPEL_PRODI.get(p.nama, URGENSI_MAPEL_PRODI['DEFAULT'])

        rec = StudentRecommendation.objects.create(
            student=profile,
            prodi=p,
            rank=rank_idx + 1,
            match_percentage=pct_val,
            alasan_kecocokan=(
                f"Kesesuaian akademik terhitung dari nilai TKA relevan (C1: {item['c1']:.1f}) dan "
                f"rata-rata rapor relevan (C2: {item['c2']:.1f}) dengan formula pembobotan 60% TKA : 40% Rapor."
            ),
            analisis_mapel=(
                f"Mata pelajaran pendukung resmi: {codes_str}. "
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
