from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.models import StudentProfile
from .models import StudentRecommendation, CareerRoadmap
from .engine import calculate_student_recommendations

class Top5RecommendationsAPIView(APIView):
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

        # Ensure recommendations exist
        recs = StudentRecommendation.objects.filter(student=profile).order_by('rank')
        if not recs.exists():
            calculate_student_recommendations(profile)
            recs = StudentRecommendation.objects.filter(student=profile).order_by('rank')

        data = []
        for r in recs:
            p = r.prodi
            data.append({
                'rank': r.rank,
                'prodi_id': p.id,
                'prodi_name': p.nama,
                'fakultas': p.fakultas,
                'match_percentage': r.match_percentage,
                'alasan_kecocokan': r.alasan_kecocokan,
                'analisis_mapel': r.analisis_mapel,
                'peluang_karier': [k.strip() for k in p.peluang_karier.split(',') if k.strip()],
                'career_gap': p.career_gap,
                'sumber_resmi_nama': p.sumber_resmi_nama,
                'sumber_resmi_url': p.sumber_resmi_url,
                'daya_tampung': p.daya_tampung,
                'tingkat_keketatan': p.tingkat_keketatan,
            })

        return Response({
            'student_id': profile.id,
            'student_name': profile.user.full_name,
            'recommendations': data
        })


class CareerRoadmapAPIView(APIView):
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

        roadmap, _ = CareerRoadmap.objects.get_or_create(
            student=profile,
            defaults={'target_prodi': profile.cita_cita or 'Teknik Informatika'}
        )

        return Response({
            'student_id': profile.id,
            'target_prodi': roadmap.target_prodi,
            'tahun_1': roadmap.tahun_1,
            'tahun_2': roadmap.tahun_2,
            'tahun_3': roadmap.tahun_3,
            'tahun_4': roadmap.tahun_4,
            'is_edited_by_student': roadmap.is_edited_by_student,
            'status_review_bk': roadmap.status_review_bk,
        })

    def post(self, request):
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

        roadmap, _ = CareerRoadmap.objects.get_or_create(student=profile)
        roadmap.tahun_1 = request.data.get('tahun_1', roadmap.tahun_1)
        roadmap.tahun_2 = request.data.get('tahun_2', roadmap.tahun_2)
        roadmap.tahun_3 = request.data.get('tahun_3', roadmap.tahun_3)
        roadmap.tahun_4 = request.data.get('tahun_4', roadmap.tahun_4)
        if request.data.get('target_prodi'):
            roadmap.target_prodi = request.data.get('target_prodi')
        roadmap.is_edited_by_student = True
        roadmap.save()

        return Response({
            'success': True,
            'message': 'Draf Career Roadmap berhasil diperbarui oleh siswa!',
            'roadmap': {
                'tahun_1': roadmap.tahun_1,
                'tahun_2': roadmap.tahun_2,
                'tahun_3': roadmap.tahun_3,
                'tahun_4': roadmap.tahun_4,
            }
        })
