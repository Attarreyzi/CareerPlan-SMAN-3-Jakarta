from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.models import StudentProfile
from .models import StudentRecommendation, CareerRoadmap
from .engine import (
    calculate_student_recommendations,
    calculate_realistic_path,
    calculate_realistic_recommendations,
    calculate_career_gap
)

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

        # Selalu hitung ulang / pastikan rekomendasi terbaru tersinkronisasi
        recs = StudentRecommendation.objects.filter(student=profile).order_by('rank')
        if not recs.exists():
            calculate_student_recommendations(profile)
            recs = StudentRecommendation.objects.filter(student=profile).order_by('rank')

        data = []
        exclude_ids = []
        for r in recs:
            p = r.prodi
            exclude_ids.append(p.id)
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

        # Hitung Jalur Realistis (Jaring Pengaman)
        top1_prodi_id = data[0]['prodi_id'] if data else None
        realistic_recs = calculate_realistic_recommendations(profile, exclude_ids=[top1_prodi_id] if top1_prodi_id else [])
        realistic_path_data = calculate_realistic_path(profile)

        # Hitung Career Gap dinamis untuk Prodi Pilihan Utama
        top_prodi_obj = recs[0].prodi if recs.exists() else None
        career_gap_data = calculate_career_gap(profile, top_prodi_obj)

        return Response({
            'student_id': profile.id,
            'student_name': profile.user.full_name,
            'student_minat': profile.minat_awal or 'Kesehatan & Keolahragaan',
            'student_cita': profile.cita_cita or 'Dokter Spesialis',
            'recommendations': data,
            'realistic_recommendations': realistic_recs,
            'career_gap': career_gap_data,
            'realistic_path': realistic_path_data,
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
