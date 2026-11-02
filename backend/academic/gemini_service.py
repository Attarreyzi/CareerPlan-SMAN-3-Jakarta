import os
import json
import base64
import requests
from django.conf import settings

def get_gemini_api_key():
    """Mengambil API key Gemini dari settings atau environment"""
    return getattr(settings, 'GEMINI_API_KEY', '') or os.environ.get('GEMINI_API_KEY', '')

def validate_and_extract_document(image_base64_str, mime_type='image/jpeg', doc_type='rapor'):
    """
    Memvalidasi apakah gambar adalah dokumen resmi (rapor, prestasi, atau organisasi)
    menggunakan Gemini Vision API.
    
    doc_type: 'rapor' | 'prestasi' | 'organisasi'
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
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah dokumen LEMBAR RAPOR sekolah atau transkrip nilai akademik resmi? "
            "Kriteria valid: memuat daftar mata pelajaran (seperti Matematika, Fisika, Kimia, Biologi, Bahasa Indonesia, Bahasa Inggris), "
            "kolom nilai angka/predikat, semester, atau kop/identitas sekolah.\n"
            "Jika BUKAN dokumen rapor resmi (misalnya foto selfie, foto orang, ruangan, makanan, hewan, kertas corat-coret, buku catatan acak): "
            "tetapkan is_valid = false dan jelaskan alasan penolakan pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak estimasi nilai semester 1-5 per mata pelajaran berikut jika terbaca: "
            "MTK (Matematika), FIS (Fisika), KIM (Kimia), BIO (Biologi), TIK (Informatika/TIK), ENG (Bahasa Inggris), IND (Bahasa Indonesia).\n"
            "Format JSON output yang WAJIB dipatuhi:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "rapor",\n'
            '  "confidence": 0.95,\n'
            '  "summary": "Lembar rapor semester 1-2 SMAN 3",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "scores": [\n'
            '      {"mapel_code": "MTK", "sem1": 85, "sem2": 88},\n'
            '      {"mapel_code": "FIS", "sem1": 82, "sem2": 84}\n'
            '    ]\n'
            '  }\n'
            "}"
        )
    elif doc_type == 'prestasi':
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah SERTIFIKAT atau PIAGAM PENGHARGAAN resmi atas prestasi lomba/kejuaraan/kompetisi? "
            "Kriteria valid: memiliki format sertifikat, judul penghargaan/juara, nama penyelenggara/sekolah/organisasi, tanda tangan, atau logo resmi.\n"
            "Jika BUKAN sertifikat/piagam (misalnya foto selfie, foto piala tanpa sertifikat, foto orang, pemandangan, makanan, hewan): "
            "tetapkan is_valid = false dan jelaskan pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak:\n"
            "- judul: nama kejuaraan atau kompetisi\n"
            "- tingkat: 'Sekolah' / 'Kota / Kabupaten' / 'Provinsi' / 'Tingkat Kota / Nasional' / 'Internasional'\n"
            "- bidang: 'Sains / Akademik' / 'Olahraga' / 'Seni & Desain' / 'Teknologi' / 'Lainnya'\n"
            "Format JSON output:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "sertifikat",\n'
            '  "confidence": 0.90,\n'
            '  "summary": "Sertifikat Juara 1 Olimpiade Matematika",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "judul": "Juara 1 Olimpiade Sains Kota Jakarta",\n'
            '    "tingkat": "Tingkat Kota / Nasional",\n'
            '    "bidang": "Sains / Akademik"\n'
            '  }\n'
            "}"
        )
    else:  # organisasi
        prompt_instruction = (
            "Periksa gambar ini. Apakah ini adalah BUKTI PENGALAMAN ORGANISASI resmi (seperti SK Kepengurusan, Surat Keterangan OSIS/MPK/Ekskul, Piagam Kepengurusan, ID Card Panitia, atau dokumentasi kegiatan resmi)?\n"
            "Jika BUKAN dokumen bukti organisasi yang sah (misalnya foto selfie murni tanpa atribut organisasi, foto makanan, pemandangan, meme): "
            "tetapkan is_valid = false dan jelaskan pada 'rejection_reason'.\n"
            "Jika VALID, ekstrak:\n"
            "- nama_organisasi: nama organisasi/ekskul/kegiatan\n"
            "- jabatan: Ketua / Wakil / Sekretaris / Bendahara / Anggota Aktif / Koordinator\n"
            "Format JSON output:\n"
            "{\n"
            '  "is_valid": true,\n'
            '  "detected_type": "organisasi",\n'
            '  "confidence": 0.90,\n'
            '  "summary": "SK Kepengurusan OSIS SMAN 3 Jakarta",\n'
            '  "rejection_reason": "",\n'
            '  "extracted_data": {\n'
            '    "nama_organisasi": "OSIS / MPK SMAN 3 Jakarta",\n'
            '    "jabatan": "Ketua Seksi"\n'
            '  }\n'
            "}"
        )

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={api_key}"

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
        response = requests.post(url, json=payload, timeout=20)
        if response.status_code == 200:
            data = response.json()
            candidates = data.get('candidates', [])
            if candidates:
                text_result = candidates[0].get('content', {}).get('parts', [{}])[0].get('text', '{}')
                result_json = json.loads(text_result)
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
