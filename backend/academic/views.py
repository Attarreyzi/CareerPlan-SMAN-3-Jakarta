from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.models import StudentProfile
from .models import RaporNilai, PrestasiLomba, PengalamanOrganisasi, TkaNilai

class RaporNilaiAPIView(APIView):
    def get(self, request):
        student_id = request.query_params.get('student_id')
        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        # Make sure default subjects exist
        default_mapels = ['MTK', 'FIS', 'KIM', 'BIO', 'TIK', 'ENG', 'IND']
        for m in default_mapels:
            RaporNilai.objects.get_or_create(student=profile, mapel_code=m)

        rapor_objs = RaporNilai.objects.filter(student=profile)
        rapor_list = []
        total_avg = 0.0
        highest_avg = 0.0
        top_subject = '-'

        for r in rapor_objs:
            avg = r.average_score
            total_avg += avg
            if avg > highest_avg:
                highest_avg = avg
                top_subject = f"{r.mapel_name} ({avg})"

            rapor_list.append({
                'mapel_code': r.mapel_code,
                'mapel_name': r.mapel_name,
                'sem1': float(r.semester_1),
                'sem2': float(r.semester_2),
                'sem3': float(r.semester_3),
                'sem4': float(r.semester_4),
                'sem5': float(r.semester_5),
                'average': avg
            })

        grand_avg = round(total_avg / (len(rapor_list) or 1), 1)

        return Response({
            'student_id': profile.id,
            'student_name': profile.user.full_name,
            'rapor': rapor_list,
            'grand_average': grand_avg,
            'top_subject': top_subject,
        })

    def post(self, request):
        student_id = request.data.get('student_id')
        rapor_data = request.data.get('rapor', [])

        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        for item in rapor_data:
            mapel_code = item.get('mapel_code')
            if not mapel_code:
                continue
            mapel_name = item.get('mapel_name')
            defaults = {
                'semester_1': item.get('sem1', 0),
                'semester_2': item.get('sem2', 0),
                'semester_3': item.get('sem3', 0),
                'semester_4': item.get('sem4', 0),
                'semester_5': item.get('sem5', 0),
            }
            if mapel_name:
                defaults['mapel_name'] = mapel_name
            RaporNilai.objects.update_or_create(
                student=profile,
                mapel_code=mapel_code,
                defaults=defaults
            )

        return Response({
            'success': True,
            'message': 'Nilai rapor semester 1–5 berhasil disimpan ke database SMAN 3 Jakarta!'
        })


class PortofolioAPIView(APIView):
    def get(self, request):
        student_id = request.query_params.get('student_id')
        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        prestasi = PrestasiLomba.objects.filter(student=profile).values('id', 'judul', 'tingkat', 'poin')
        organisasi = PengalamanOrganisasi.objects.filter(student=profile).values('id', 'nama_organisasi', 'jabatan', 'poin')

        return Response({
            'prestasi': list(prestasi),
            'organisasi': list(organisasi)
        })

    def post(self, request):
        action_type = request.data.get('type') # 'prestasi' or 'organisasi'
        student_id = request.data.get('student_id')
        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        if action_type == 'prestasi':
            judul = request.data.get('judul', 'Sertifikat Prestasi Baru Siswa')
            tingkat = request.data.get('tingkat', 'Tingkat Kota / Nasional')
            poin = int(request.data.get('poin', 80))
            obj = PrestasiLomba.objects.create(student=profile, judul=judul, tingkat=tingkat, poin=poin)
            return Response({'success': True, 'item': {'id': obj.id, 'judul': obj.judul, 'tingkat': obj.tingkat, 'poin': obj.poin}})
        
        elif action_type == 'organisasi':
            nama = request.data.get('nama_organisasi', 'Pengurus Ekstrakurikuler Bidang Minat SMAN 3')
            jabatan = request.data.get('jabatan', 'Anggota Aktif')
            poin = int(request.data.get('poin', 70))
            obj = PengalamanOrganisasi.objects.create(student=profile, nama_organisasi=nama, jabatan=jabatan, poin=poin)
            return Response({'success': True, 'item': {'id': obj.id, 'nama_organisasi': obj.nama_organisasi, 'jabatan': obj.jabatan, 'poin': obj.poin}})

        return Response({'error': 'Tipe portofolio tidak dikenal'}, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request):
        action_type = request.data.get('type')
        item_id = request.data.get('id')

        if action_type == 'prestasi':
            PrestasiLomba.objects.filter(id=item_id).delete()
            return Response({'success': True, 'message': 'Prestasi berhasil dihapus'})
        elif action_type == 'organisasi':
            PengalamanOrganisasi.objects.filter(id=item_id).delete()
            return Response({'success': True, 'message': 'Pengalaman organisasi berhasil dihapus'})

        return Response({'error': 'Item tidak ditemukan'}, status=status.HTTP_400_BAD_REQUEST)


class ValidateDocumentAPIView(APIView):
    """
    Endpoint untuk validasi berkas fisik (Rapor, Sertifikat Prestasi, SK Organisasi)
    menggunakan AI Vision untuk mencegah unggahan foto selfie/sembarangan/palsu.
    """
    def post(self, request):
        image_data = request.data.get('image')
        doc_type = request.data.get('doc_type', 'rapor') # 'rapor' | 'prestasi' | 'organisasi'

        if not image_data:
            return Response({
                'is_valid': False,
                'rejection_reason': 'Tidak ada berkas gambar yang dikirimkan.'
            }, status=status.HTTP_400_BAD_REQUEST)

        from .gemini_service import validate_and_extract_document
        result = validate_and_extract_document(image_data, doc_type=doc_type)

        return Response(result, status=status.HTTP_200_OK)


class ChatbotKonselorAPIView(APIView):
    """
    Endpoint AI Chatbot Konselor Karier SMAN 3 Jakarta.
    Menerima pertanyaan siswa + konteks opsional, mengembalikan jawaban dari DeepSeek AI.
    Mendukung pertanyaan teks bebas maupun nomor indeks tombol FAQ preset (1-4).
    """
    def post(self, request):
        raw_question = request.data.get('question', '')
        preset_map = {
            1: "Apa prospek karier jurusan rekomendasi utama saya?",
            2: "Mata pelajaran apa yang paling krusial untuk ditingkatkan?",
            3: "Apa perbedaan jurusan peringkat 1 dan peringkat 2?",
            4: "Bagaimana tahapan seleksi masuk perguruan tinggi negeri?",
        }

        if isinstance(raw_question, int) or (isinstance(raw_question, str) and raw_question.isdigit() and int(raw_question) in preset_map):
            question = preset_map.get(int(raw_question), str(raw_question))
        else:
            question = str(raw_question).strip()

        if not question:
            return Response({'error': 'Pertanyaan tidak boleh kosong.'}, status=status.HTTP_400_BAD_REQUEST)

        # Ambil konteks siswa opsional
        student_context = request.data.get('student_context', None)

        from .deepseek_service import chatbot_konselor
        answer = chatbot_konselor(question, student_context=student_context)

        return Response({
            'success': True,
            'answer': answer,
            'question': question,
        }, status=status.HTTP_200_OK)


class TkaNilaiAPIView(APIView):
    """
    Endpoint untuk mengambil dan menyimpan nilai Tes Kemampuan Akademik (TKA)
    dengan mata pelajaran standar:
    - Matematika
    - Bahasa Indonesia
    - Bahasa Inggris
    - Mapel Pilihan (Fisika/Kimia/Biologi, dll.)
    """
    def get(self, request):
        student_id = request.query_params.get('student_id')
        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        tka, _ = TkaNilai.objects.get_or_create(
            student=profile,
            defaults={
                'nilai_matematika': 88.0,
                'nilai_bahasa_indonesia': 85.0,
                'nilai_bahasa_inggris': 87.0,
                'mapel_pilihan_nama': 'Fisika / Sains Peminatan',
                'nilai_mapel_pilihan': 86.0
            }
        )

        return Response({
            'success': True,
            'student_id': profile.id,
            'student_name': profile.user.full_name,
            'tka': {
                'matematika': float(tka.nilai_matematika),
                'bahasa_indonesia': float(tka.nilai_bahasa_indonesia),
                'bahasa_inggris': float(tka.nilai_bahasa_inggris),
                'mapel_pilihan_nama': tka.mapel_pilihan_nama,
                'mapel_pilihan_nilai': float(tka.nilai_mapel_pilihan),
                'average': tka.average_score,
                'bukti_dokumen_url': tka.bukti_dokumen_url or '',
            }
        })

    def post(self, request):
        student_id = request.data.get('student_id')
        tka_data = request.data.get('tka')

        if not tka_data or not isinstance(tka_data, dict) or len(tka_data) == 0:
            return Response({'error': 'Data nilai TKA wajib diisi lengkap.'}, status=status.HTTP_400_BAD_REQUEST)

        # Validasi rentang nilai 0 - 100
        for key in ['matematika', 'bahasa_indonesia', 'bahasa_inggris', 'mapel_pilihan_nilai']:
            if key in tka_data:
                try:
                    val = float(tka_data[key])
                    if val < 0 or val > 100:
                        return Response({'error': f'Nilai {key} harus berada di antara 0 sampai 100.'}, status=status.HTTP_400_BAD_REQUEST)
                except (ValueError, TypeError):
                    return Response({'error': f'Nilai {key} tidak valid.'}, status=status.HTTP_400_BAD_REQUEST)

        profile = None
        if student_id:
            try:
                profile = StudentProfile.objects.filter(id=int(student_id)).first()
            except (ValueError, TypeError):
                profile = None
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        tka, _ = TkaNilai.objects.get_or_create(student=profile)

        if 'matematika' in tka_data:
            tka.nilai_matematika = tka_data['matematika']
        if 'bahasa_indonesia' in tka_data:
            tka.nilai_bahasa_indonesia = tka_data['bahasa_indonesia']
        if 'bahasa_inggris' in tka_data:
            tka.nilai_bahasa_inggris = tka_data['bahasa_inggris']
        if 'mapel_pilihan_nama' in tka_data:
            tka.mapel_pilihan_nama = tka_data['mapel_pilihan_nama']
        if 'mapel_pilihan_nilai' in tka_data:
            tka.nilai_mapel_pilihan = tka_data['mapel_pilihan_nilai']
        if 'bukti_dokumen_url' in tka_data:
            tka.bukti_dokumen_url = tka_data['bukti_dokumen_url']

        tka.save()

        return Response({
            'success': True,
            'message': 'Nilai TKA berhasil disimpan ke database!',
            'average': tka.average_score,
            'tka': {
                'matematika': float(tka.nilai_matematika),
                'bahasa_indonesia': float(tka.nilai_bahasa_indonesia),
                'bahasa_inggris': float(tka.nilai_bahasa_inggris),
                'mapel_pilihan_nama': tka.mapel_pilihan_nama,
                'mapel_pilihan_nilai': float(tka.nilai_mapel_pilihan),
                'average': tka.average_score,
            }
        })

