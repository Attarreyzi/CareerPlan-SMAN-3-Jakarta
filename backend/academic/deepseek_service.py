"""
DeepSeek AI Chatbot Service for SMAN 3 Jakarta Career Planning System.
Ditenagai model DeepSeek (via Groq Cloud Free Tier atau Direct DeepSeek API)
khusus sebagai Konselor Karier Interaktif Siswa.
"""

import os
import re
import requests
from django.conf import settings

def get_deepseek_api_key():
    """Mengambil API key DeepSeek resmi dari settings atau environment"""
    try:
        if settings.configured:
            return getattr(settings, 'DEEPSEEK_API_KEY', '') or os.environ.get('DEEPSEEK_API_KEY', '')
    except Exception:
        pass
    return os.environ.get('DEEPSEEK_API_KEY', '')

def get_groq_api_key():
    """Mengambil API key Groq (Free Provider DeepSeek R1) dari settings atau environment"""
    try:
        if settings.configured:
            return getattr(settings, 'GROQ_API_KEY', '') or os.environ.get('GROQ_API_KEY', '')
    except Exception:
        pass
    return os.environ.get('GROQ_API_KEY', '')

def clean_deepseek_r1_response(text: str) -> str:
    """
    Membersihkan tag <think>...</think> dan format markdown mentah
    agar jawaban yang tampil ke siswa rapi, singkat, dan langsung to-the-point.
    """
    if not text:
        return ""
    # Hapus blok <think>...</think>
    cleaned = re.sub(r'<think>.*?</think>', '', text, flags=re.DOTALL)
    cleaned = cleaned.strip()
    if not cleaned:
        cleaned = re.sub(r'</?think>', '', text).strip()
    # Format markdown bold **teks** menjadi <b>teks</b>
    cleaned = re.sub(r'\*\*(.*?)\*\*', r'<b>\1</b>', cleaned)
    return cleaned

def build_system_prompt(student_context: dict = None) -> str:
    """Menyusun system instruction untuk DeepSeek AI Konselor Teladan"""
    context_text = ""
    if student_context:
        context_text = f"""
Data siswa yang sedang berkonsultasi:
- Nama: {student_context.get('nama', '-')}
- Kelas: {student_context.get('kelas', '-')}
- Minat: {student_context.get('minat', '-')}
- Cita-cita: {student_context.get('cita_cita', '-')}
- Prodi Rekomendasi Utama: {student_context.get('prodi_utama', '-')}
- Rata-rata Rapor: {student_context.get('rata_rapor', '-')}
"""

    return f"""Anda adalah Sistem Konselor Bimbingan Karier Digital SMAN 3 Jakarta.
Tugas: Memberikan konsultasi perencanaan studi lanjut perguruan tinggi, seleksi SNBP/SNBT, peminatan program studi, dan prospek karier.
{context_text}
Ketentuan Wajib Respon:
1. Format: Wajib SINGKAT, PADAT, dan LANGSUNG PADA INTI (To-The-Point). Maksimal 2-3 kalimat penjelasan atau maksimal 3 poin ringkas. Jangan membuat paragraf panjang.
2. Nada Bicara: Bahasa Indonesia formal, santun, lugas, dan profesional. JANGAN gunakan kata ganti orang ketiga/informal seperti 'kamu', 'kakak', atau 'adik'.
3. Tanpa Simbol Markdown Mentah: Jangan gunakan tanda bintang ganda (**) untuk menebalkan teks. Gunakan tag HTML <b>teks</b> atau tulis langsung.
4. Fokus: Berikan rujukan faktual yang langsung dapat ditindaklanjuti siswa."""

def chatbot_konselor(question: str, student_context: dict = None) -> str:
    """
    Fungsi utama Chatbot Konselor Karier SMAN 3 Jakarta ditenagai DeepSeek.
    Prioritas:
    1. Groq Cloud API (Free Tier DeepSeek R1 Distill 70B - Sangat Cepat & Gratis)
    2. DeepSeek Official API (DeepSeek-Chat V3)
    3. Sistem Pakar Offline Cerdas (Fallback jika tanpa API key / internet terputus)
    """
    question = question.strip() if question else ""
    if not question:
        return "Halo! Ada yang bisa Guru BK AI bantu terkait rencana kuliah dan kariermu hari ini?"

    groq_key = get_groq_api_key().strip()
    deepseek_key = get_deepseek_api_key().strip()
    system_prompt = build_system_prompt(student_context)

    # -------------------------------------------------------------
    # Opsi 1: GROQ Cloud (Free Ultra-Fast AI Engine)
    # -------------------------------------------------------------
    if groq_key:
        groq_models = ["qwen/qwen3.8-27b", "openai/gpt-oss-120b"]
        for g_model in groq_models:
            try:
                groq_url = "https://api.groq.com/openai/v1/chat/completions"
                headers = {
                    "Authorization": f"Bearer {groq_key}",
                    "Content-Type": "application/json"
                }
                payload = {
                    "model": g_model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": question}
                    ],
                    "temperature": 0.6,
                    "max_tokens": 1024
                }
                resp = requests.post(groq_url, json=payload, headers=headers, timeout=18)
                if resp.status_code == 200:
                    result_json = resp.json()
                    msg = result_json.get("choices", [{}])[0].get("message", {})
                    raw_answer = msg.get("content", "") or msg.get("reasoning", "")
                    clean_answer = clean_deepseek_r1_response(raw_answer)
                    if clean_answer:
                        return clean_answer
            except Exception:
                continue

    # -------------------------------------------------------------
    # Opsi 2: DeepSeek Official API (DeepSeek-Chat)
    # -------------------------------------------------------------
    if deepseek_key:
        try:
            ds_url = "https://api.deepseek.com/chat/completions"
            headers = {
                "Authorization": f"Bearer {deepseek_key}",
                "Content-Type": "application/json"
            }
            payload = {
                "model": "deepseek-chat",
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": question}
                ],
                "temperature": 0.7,
                "max_tokens": 800
            }
            resp = requests.post(ds_url, json=payload, headers=headers, timeout=20)
            if resp.status_code == 200:
                result_json = resp.json()
                answer = result_json.get("choices", [{}])[0].get("message", {}).get("content", "")
                if answer:
                    return answer.strip()
        except Exception:
            pass

    # -------------------------------------------------------------
    # Opsi 3: Smart Offline Fallback (Sistem Pakar Konselor Karier)
    # -------------------------------------------------------------
    return _smart_offline_counselor(question, student_context)


def _smart_offline_counselor(question: str, ctx: dict = None) -> str:
    """
    Sistem Pakar Konselor Karier SMAN 3 Jakarta (Offline / Fallback Mandiri).
    Memberikan jawaban akurat dan terstruktur sesuai data sekolah dan PTN
    ketika sistem berjalan tanpa koneksi API pihak ketiga.
    """
    q = question.lower()
    nama = ctx.get('nama', 'Siswa') if ctx else 'Siswa Teladan'
    kelas = ctx.get('kelas', 'XII') if ctx else 'XII'

    if any(k in q for k in ['beasiswa', 'biaya', 'finansial', 'kip', 'ukt']):
        return (
            f"Halo {nama}! Untuk pembiayaan kuliah di PTN/PTS, ada beberapa opsi utama yang bisa kamu manfaatkan:\n\n"
            "1. KIP Kuliah Kemendikbud: Membebaskan biaya UKT hingga semester 8 dan memberikan bantuan biaya hidup bulanan.\n"
            "2. Beasiswa Indonesia Maju (BIM) & Unggulan: Terbuka bagi siswa berprestasi olimpiade (OSN, FLS2N, O2SN) dan riset ilmiah.\n"
            "3. Beasiswa Swasta & Korporasi: Seperti Djarum Beasiswa Plus, Sea Scholarship, BCA Finance, dan Tanoto Foundation (umumnya semester 2-4).\n\n"
            "Pastikan dokumen portofolio dan prestasi non-akademikmu sudah diunggah di sistem BK agar kami bisa bantu validasi dan rekomendasikan!"
        )

    if any(k in q for k in ['prospek', 'gaji', 'kerja', 'karir', 'lulusan', 'peluang', 'lapangan']):
        return (
            f"Terkait prospek karier untuk siswa kelas {kelas}:\n\n"
            "1. Bidang Sains, Data & Rekayasa: Lulusan Ilmu Komputer, Teknik Elektro, dan Sains Data memiliki serapan kerja >90% dalam 6 bulan pertama dengan peran Software Engineer, Data Analyst, hingga AI Engineer.\n"
            "2. Bidang Kesehatan & Kedokteran: Profesi Dokter, Biomedis, dan Farmasi memiliki demand yang selalu tinggi dan stabilitas jangka panjang.\n"
            "3. Bidang Bisnis, Keuangan & Hukum: Posisi Corporate Lawyer, Investment Banking, dan Strategic Management tetap menjadi primadona lulusan kampus papan atas (UI, ITB, UGM).\n\n"
            "Kuncinya adalah mengombinasikan IPK yang baik dengan pengalaman kepemimpinan organisasi di sekolah!"
        )

    if any(k in q for k in ['sertifikasi', 'portofolio', 'skill', 'pelatihan', 'lomba']):
        return (
            f"Untuk memperkuat portofolio seleksi kuliah sejak SMA:\n\n"
            "1. Bidang Teknologi & Sains: Ikuti kursus fundamental bersertifikat (Python, Cloud, Data) dan ajang Karya Ilmiah Remaja (KIR/KoPSI).\n"
            "2. Bidang Kepemimpinan: Sertifikat kepengurusan OSIS/MPK/Ekskul atau panitia kegiatan sekolah memiliki nilai tambah signifikan di seleksi berkas SNBP dan Jalur Mandiri Berprestasi.\n"
            "3. Bahasa & Komunikasi: Sertifikat TOEFL/IELTS atau kompetisi debat bahasa Inggris membuka jalan untuk kelas internasional (IUP).\n\n"
            "Semua berkas sertifikat bisa kamu simpan dan validasi di Tahap 1 Portofolio sistem ini."
        )

    if any(k in q for k in ['snbp', 'snbt', 'mandiri', 'kuota', 'eligibel', 'ptn', 'jalur', 'utbk']):
        return (
            f"Panduan Strategi Masuk PTN untuk siswa SMAN 3 Jakarta:\n\n"
            "1. SNBP (Seleksi Nasional Berdasarkan Prestasi): Kuota eligible SMAN 3 adalah 40% terbaik (Akreditasi A). Fokus pada konsistensi nilai rapor semester 1-5 dan portofolio prestasi penunjang linier.\n"
            "2. SNBT (UTBK): Kunci utama adalah latihan Tes Potensi Skolastik (TPS) dan Penalaran Matematika secara intensif. Mulai targetkan tryout mingguan.\n"
            "3. Jalur Mandiri Berprestasi (PPKB UI, Talent Scouting, PBUB UGM): Pilihan cadangan strategis yang sangat menguntungkan bagi alumni Teladan 3.\n\n"
            "Konsultasikan pilihan prodi nomor 1 dan 2 kamu dengan Guru BK agar tidak tumpang tindih dengan teman sekelas!"
        )

    return (
        f"Pertanyaan yang sangat bagus, {nama}! Berdasarkan profil dan peminatanmu di kelas {kelas}, "
        "kunci sukses seleksi studi lanjut adalah menyelaraskan nilai rapor unggulanmu dengan program studi yang tepat.\n\n"
        "Kamu bisa mengecek Rekomendasi Top 5 Program Studi yang sudah dihitung sistem di Langkah 3 untuk membandingkan tingkat kecocokan skor dan peluang kariernya. "
        "Jika ingin berdiskusi lebih mendalam mengenai strategi pemilahan prodi, pintu ruang BK SMAN 3 selalu terbuka untukmu. Terus semangat berjuang, Teladan Muda!"
    )
