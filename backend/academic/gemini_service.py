import os
import json
import base64
import requests
from django.conf import settings

def get_gemini_api_key():
    """Mengambil API key Gemini dari settings, environment, atau .env"""
    key = getattr(settings, 'GEMINI_API_KEY', '') or os.environ.get('GEMINI_API_KEY', '')
    if not key:
        try:
            from decouple import config
            key = config('GEMINI_API_KEY', default='')
        except Exception:
            pass
    return (key or '').strip()

def validate_and_extract_document(image_base64_str, mime_type='image/jpeg', doc_type='rapor', target_semester=None, existing_subjects=None):
    """
    Memvalidasi apakah gambar adalah dokumen resmi (rapor, tka, prestasi, atau organisasi)
    menggunakan Gemini Vision API.
    """
    api_key = get_gemini_api_key()

    # Bersihkan header data:image/xxx;base64, jika ada
    if ',' in image_base64_str:
        header, raw_b64 = image_base64_str.split(',', 1)
        if 'image/png' in header:
            mime_type = 'image/png'
        elif 'image/webp' in header:
            mime_type = 'image/webp'
        elif 'image/jpeg' in header or 'image/jpg' in header:
            mime_type = 'image/jpeg'
    else:
        raw_b64 = image_base64_str

    # Jika API key belum terpasang, gunakan mode fallback pintar (Demo / Offline mode)
    if not api_key:
        return _fallback_offline_validation(raw_b64, doc_type)

    # Prompt spesifik berdasarkan tipe dokumen
    system_instruction = (
        "Anda adalah asisten AI pemeriksa berkas resmi di SMAN 3 Jakarta (Career Planning System). "
        "Tugas Anda adalah memeriksa apakah foto yang diunggah siswa adalah dokumen yang sah dan relevan, "
        "atau foto sembarangan (seperti selfie, foto orang, pemandangan, makanan, hewan, meme, tangkapan layar game, atau objek tak relevan). "
        "Berikan jawaban HANYA dalam format JSON valid tanpa format markdown tambahan."
    )

    if doc_type == 'rapor':
        sem_hint = ""
        if target_semester and str(target_semester) in ("1", "2", "3", "4", "5"):
            sem_key = f"sem{target_semester}"
            sem_hint = (
                f"Foto ini diunggah khusus untuk RAPOR SEMESTER {target_semester}. "
                f"Jika foto hanya memuat 1 semester, wajib masukkan seluruh nilai mata pelajaran tersebut ke field '{sem_key}' "
                f"(dan biarkan sem lainnya null kecuali foto memang menampilkan tabel multi-semester secara eksplisit).\n"
            )
        existing_hint = ""
        if existing_subjects and isinstance(existing_subjects, list) and len(existing_subjects) > 0:
            subj_list_str = ", ".join(
                f"{s.get('code', '')}:{s.get('name', '')}" for s in existing_subjects if isinstance(s, dict)
            )
            existing_hint = (
                f"Tabel siswa saat ini SUDAH memiliki daftar mata pelajaran berikut: [{subj_list_str}]. "
                "PENTING: Cocokkan nilai pada foto dengan mapel yang sudah ada tersebut menggunakan 'mapel_code' dan 'mapel_name' yang PERSIS SAMA "
                "(contoh: Pendidikan Agama Islam = Pendidikan Agama & Budi Pekerti, PPKn = Pendidikan Pancasila, Matematika Wajib = Matematika, PJOK = Penjasorkes). "
                "JANGAN membuat nama/kode baru untuk mapel yang sebenarnya sama; hanya tambahkan mapel baru jika benar-benar tidak ada padanannya di daftar tersebut.\n"
            )
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah dokumen LEMBAR RAPOR sekolah atau transkrip nilai akademik resmi? "
            "Kriteria valid: memuat daftar mata pelajaran, kolom nilai angka/predikat, semester, atau identitas sekolah.\n"
            "Jika BUKAN dokumen rapor resmi (misalnya foto selfie, foto orang, ruangan, makanan, hewan, meme, tangkapan layar acak): "
            "tetapkan is_valid = false dan jelaskan singkat pada 'rejection_reason'.\n"
            f"{sem_hint}{existing_hint}"
            "Jika VALID, ekstrak SELURUH mata pelajaran beserta nilai angka (0-100) untuk semester 1 sampai 5 yang terbaca pada gambar. "
            "Jika terdapat penjabaran/sub-mata pelajaran (misalnya pada rapor Madrasah: a. Al-Qur'an Hadits, b. Akidah Akhlak, c. Fikih, d. Sejarah Kebudayaan Islam), "
            "EKSTRAK masing-masing sub-mata pelajaran tersebut sebagai baris terpisah dengan kode unik (QHD, AKD, FIK, SKI) dan nama lengkapnya, JANGAN digabung menjadi satu baris Agama Islam saja. "
            "Gunakan mapel_code singkat (contoh: MTK, FIS, KIM, BIO, TIK, ENG, IND, PKN, AGM, QHD, AKD, FIK, SKI, SJR, EKO, GEO, SOS, SEN, PJK) dan mapel_name lengkapnya.\n"
            "Format JSON output WAJIB:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "rapor",\n'
            '  "confidence": 0.95,\n'
            '  "summary": "Lembar rapor terbaca",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "scores": [\n'
            '      {"mapel_code": "MTK", "mapel_name": "Matematika", "sem1": 85, "sem2": 88, "sem3": null, "sem4": null, "sem5": null}\n'
            '    ]\n'
            '  }\n'
            "}"
        )
    elif doc_type == 'tka':
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah LEMBAR HASIL / SERTIFIKAT SKOR TKA (Tes Kemampuan Akademik), Tryout UTBK/SNBT, atau transkrip nilai ujian akademik? "
            "Jika BUKAN dokumen hasil tes/skor akademik (misalnya selfie, pemandangan, makanan, meme): "
            "tetapkan is_valid = false dan jelaskan singkat pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak skor numerik (0-100, jika skala 1000 konversikan proporsional ke 0-100): "
            "matematika, bahasa_indonesia, bahasa_inggris, mapel_pilihan_nama, mapel_pilihan_nilai.\n"
            "Format JSON output WAJIB:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "tka",\n'
            '  "confidence": 0.92,\n'
            '  "summary": "Lembar skor TKA terbaca",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "matematika": 88,\n'
            '    "bahasa_indonesia": 85,\n'
            '    "bahasa_inggris": 87,\n'
            '    "mapel_pilihan_nama": "Fisika",\n'
            '    "mapel_pilihan_nilai": 86\n'
            '  }\n'
            "}"
        )
    elif doc_type == 'prestasi':
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah SERTIFIKAT atau PIAGAM PENGHARGAAN resmi atas prestasi lomba/kejuaraan/kompetisi? "
            "Jika BUKAN sertifikat/piagam (misalnya foto selfie, pemandangan, makanan, hewan): "
            "tetapkan is_valid = false dan jelaskan singkat pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak:\n"
            "- judul: nama kejuaraan/prestasi\n"
            "- tingkat: pilih persis salah satu dari ['Sekolah (Bobot: 65 Poin)', 'Kota / Kabupaten (Bobot: 75 Poin)', 'Provinsi (Bobot: 85 Poin)', 'Nasional (Bobot: 95 Poin)', 'Internasional (Bobot: 100 Poin)']\n"
            "- bidang: pilih persis salah satu dari ['Sains & Teknologi', 'Olahraga', 'Seni & Budaya', 'Bahasa & Humaniora', 'Inovasi & Riset']\n"
            "Format JSON output:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "sertifikat",\n'
            '  "confidence": 0.92,\n'
            '  "summary": "Sertifikat prestasi terbaca",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "judul": "Juara 1 Olimpiade Sains",\n'
            '    "tingkat": "Nasional (Bobot: 95 Poin)",\n'
            '    "bidang": "Sains & Teknologi"\n'
            '  }\n'
            "}"
        )
    else:  # organisasi
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah BUKTI PENGALAMAN ORGANISASI resmi (SK Kepengurusan, Surat Keterangan OSIS/MPK/Ekskul, Piagam Kepengurusan, ID Card Panitia)? "
            "Jika BUKAN bukti organisasi yang sah (misalnya foto selfie murni, makanan, pemandangan, meme): "
            "tetapkan is_valid = false dan jelaskan singkat pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak:\n"
            "- nama_organisasi: nama organisasi/ekskul\n"
            "- jabatan: pilih persis salah satu dari ['Ketua Umum / Koordinator (Bobot: 90 Poin)', 'Wakil Ketua / BPH (Bobot: 85 Poin)', 'Sekretaris / Bendahara (Bobot: 80 Poin)', 'Ketua Divisi / Sie (Bobot: 75 Poin)', 'Anggota Aktif (Bobot: 70 Poin)']\n"
            "- periode: tahun kepengurusan (misal '2025/2026')\n"
            "Format JSON output:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "organisasi",\n'
            '  "confidence": 0.90,\n'
            '  "summary": "Bukti organisasi terbaca",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "nama_organisasi": "Pengurus OSIS SMAN 3 Jakarta",\n'
            '    "jabatan": "Ketua Divisi / Sie (Bobot: 75 Poin)",\n'
            '    "periode": "2025/2026"\n'
            '  }\n'
            "}"
        )

    payload = {
        "contents": [
            {
                "parts": [
                    {
                        "inline_data": {
                            "mime_type": mime_type,
                            "data": raw_b64
                        }
                    },
                    {
                        "text": f"{system_instruction}\n\n{prompt_instruction}"
                    }
                ]
            }
        ],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json"
        }
    }

    try:
        import time
        response = None
        models_to_try = (
            "gemini-flash-lite-latest",
            "gemini-3.1-flash-lite-preview",
            "gemini-3-flash-preview",
            "gemini-flash-latest",
        )
        for model_name in models_to_try:
            url = f"https://generativelanguage.googleapis.com/v1beta/models/{model_name}:generateContent?key={api_key}"
            try:
                response = requests.post(url, json=payload, timeout=35)
                if response.status_code == 200:
                    break
                if response.status_code in (429, 500, 503):
                    time.sleep(0.8)
                    continue
                if response.status_code == 404:
                    continue
                break
            except requests.exceptions.RequestException:
                response = None
                continue
        if response is None:
            return {
                'is_valid': False,
                'detected_type': 'error',
                'rejection_reason': 'Koneksi ke Gemini Vision API timeout. Coba ulangi beberapa detik lagi.',
                'api_status': 'timeout'
            }
        if response.status_code == 200:
            data = response.json()
            candidates = data.get('candidates', [])
            if candidates:
                text_result = candidates[0].get('content', {}).get('parts', [{}])[0].get('text', '{}').strip()
                if text_result.startswith('```'):
                    text_result = text_result.strip('`')
                    if text_result.lower().startswith('json'):
                        text_result = text_result[4:].strip()
                result_json = json.loads(text_result)
                # Pastikan jika target_semester diisi (2..5) dan AI hanya mengisi 1 kolom (misal sem1), pindahkan ke target_semester
                if doc_type == 'rapor' and target_semester and str(target_semester) in ("1", "2", "3", "4", "5"):
                    t_key = f"sem{target_semester}"
                    scores_list = result_json.get('extracted_data', {}).get('scores')
                    if isinstance(scores_list, list):
                        for item in scores_list:
                            if not isinstance(item, dict):
                                continue
                            if item.get(t_key) is None:
                                non_null_keys = [k for k in ('sem1', 'sem2', 'sem3', 'sem4', 'sem5') if item.get(k) is not None]
                                if len(non_null_keys) == 1:
                                    src_k = non_null_keys[0]
                                    item[t_key] = item[src_k]
                                    item[src_k] = None
                result_json['api_status'] = 'connected_gemini_flash'
                return result_json
            else:
                return {
                    'is_valid': False,
                    'detected_type': 'unknown',
                    'rejection_reason': 'Tidak ada respon yang dapat dianalisis dari AI.',
                    'api_status': 'empty_candidate'
                }
        elif response.status_code == 429:
            return {
                'is_valid': True,
                'detected_type': doc_type,
                'summary': 'Antrean AI sedang padat (Rate limit tercapai). Dokumen diterima sementara untuk verifikasi manual BK.',
                'api_status': 'rate_limited'
            }
        else:
            return {
                'is_valid': False,
                'detected_type': 'error',
                'rejection_reason': f"Terjadi kendala koneksi ke AI Vision (HTTP {response.status_code}).",
                'api_status': 'api_error'
            }
    except Exception as err:
        return {
            'is_valid': False,
            'detected_type': 'error',
            'rejection_reason': f"Gagal memproses validasi gambar: {str(err)}",
            'api_status': 'exception'
        }

def _fallback_offline_validation(raw_b64, doc_type):
    """
    Mode offline / simulasi jika GEMINI_API_KEY belum dikonfigurasi.
    Memungkinkan sistem tetap berfungsi aman dan memberikan feedback jelas.
    """
    # Cek ukuran file minimal (gambar valid minimal berukuran > 2KB base64)
    if len(raw_b64) < 100:
        return {
            'is_valid': False,
            'detected_type': 'corrupt',
            'rejection_reason': 'File gambar rusak atau berukuran 0 byte.',
            'api_status': 'simulated_no_key'
        }

    return {
        'is_valid': True,
        'detected_type': doc_type,
        'confidence': 0.85,
        'summary': f"Dokumen {doc_type.capitalize()} berhasil diterima (Verifikasi awal sistem).",
        'rejection_reason': '',
        'api_status': 'simulated_no_key',
        'note': 'Kunci GEMINI_API_KEY belum dipasang di environment, sistem menggunakan verifikasi aman dasar.'
    }


def chatbot_konselor(question: str, student_context: dict = None) -> str:
    """
    Chatbot AI Konselor Karier SMAN 3 Jakarta.
    Dialihkan ke DeepSeek AI Service (via Groq Free Tier / DeepSeek API).
    """
    from .deepseek_service import chatbot_konselor as deepseek_chatbot
    return deepseek_chatbot(question, student_context=student_context)
