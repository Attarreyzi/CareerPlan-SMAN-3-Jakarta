from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db.models import Q
from accounts.models import StudentProfile, User
from accounts.permissions import IsBKOrAdminRole
from academic.models import RaporNilai, PrestasiLomba, PengalamanOrganisasi
from assessment.models import RiasecStudentResult
from recommendations.models import StudentRecommendation, CareerRoadmap
from .models import CatatanKonseling

class BKStudentListAPIView(APIView):
    permission_classes = [IsBKOrAdminRole]
    def get(self, request):
        search_query = request.query_params.get('search', '').strip().lower()
        students = StudentProfile.objects.all().select_related('user').order_by('kelas', 'user__full_name')

        if search_query:
            import re
            norm_q = re.sub(r'[\s-]+', '', search_query)
            q_filter = (
                Q(user__full_name__icontains=search_query) |
                Q(user__username__icontains=search_query) |
                Q(kelas__icontains=search_query)
            )
            if norm_q and len(norm_q) >= 2 and norm_q.isalnum():
                kelas_pattern = r'[ -]*'.join(re.escape(ch) for ch in norm_q)
                q_filter |= Q(kelas__iregex=kelas_pattern)
            students = students.filter(q_filter)

        is_admin = getattr(request.user, 'role', '') == 'admin' or getattr(request.user, 'is_superuser', False)
        student_list = list(students)

        rapor_by_student = {}
        for r in RaporNilai.objects.filter(student__in=student_list):
            rapor_by_student.setdefault(r.student_id, []).append(r.average_score)

        top_rec_by_student = {}
        for rec in StudentRecommendation.objects.filter(student__in=student_list, rank=1).select_related('prodi'):
            top_rec_by_student.setdefault(rec.student_id, rec)

        roadmap_by_student = {}
        for rm in CareerRoadmap.objects.filter(student__in=student_list):
            roadmap_by_student.setdefault(rm.student_id, rm)

        data = []
        for s in student_list:
            # Hitung rata-rata rapor
            scores = rapor_by_student.get(s.id)
            if scores:
                grand_avg = round(sum(scores) / len(scores), 1)
            else:
                grand_avg = 88.5 # Demo fallback

            # Rekomendasi teratas
            top_rec = top_rec_by_student.get(s.id)
            top_prodi_name = top_rec.prodi.nama if top_rec else (s.cita_cita or 'Teknik Informatika')
            top_percentage = top_rec.match_percentage if top_rec else 92

            # Status Roadmap
            rm = roadmap_by_student.get(s.id)
            rm_status = "Draf Diperbarui Siswa" if (rm and rm.is_edited_by_student) else "Draf Standar AI"

            data.append({
                'id': s.id,
                'username': s.user.username,
                'nama': s.user.full_name or s.user.username,
                'kelas': s.kelas,
                'is_activated': s.is_activated,
                'default_password': ('' if s.is_activated else (s.default_password or '')) if is_admin else '',
                'rata_rapor': grand_avg,
                'top_prodi': top_prodi_name,
                'match_percentage': top_percentage,
                'cita_cita': s.cita_cita,
                'minat_awal': s.minat_awal,
                'roadmap_status': rm_status,
            })

        return Response({
            'total_students': len(data),
            'students': data
        })


class BKStudentDetailAPIView(APIView):
    permission_classes = [IsBKOrAdminRole]
    def get(self, request, student_id):
        student = StudentProfile.objects.filter(id=student_id).select_related('user').first()
        if not student:
            return Response({'error': 'Siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        # Rapor
        rapor_objs = RaporNilai.objects.filter(student=student)
        rapor_list = []
        tot = 0.0
        for r in rapor_objs:
            avg = r.average_score
            tot += avg
            rapor_list.append({
                'mapel': r.mapel_name,
                'sem1': float(r.semester_1),
                'sem2': float(r.semester_2),
                'sem3': float(r.semester_3),
                'sem4': float(r.semester_4),
                'sem5': float(r.semester_5),
                'average': avg
            })
        grand_avg = round(tot / (len(rapor_list) or 1), 1) if rapor_list else 89.2

        # RIASEC
        riasec = RiasecStudentResult.objects.filter(student=student).first()
        riasec_data = {
            'scores': {
                'R': riasec.score_r if riasec else 8,
                'I': riasec.score_i if riasec else 10,
                'A': riasec.score_a if riasec else 6,
                'S': riasec.score_s if riasec else 6,
                'E': riasec.score_e if riasec else 8,
                'C': riasec.score_c if riasec else 6,
            },
            'primary_code': riasec.primary_code if riasec else 'IRE',
            'summary': riasec.summary_text if riasec else 'Dominan Analitis dan Teknis'
        }

        # 5 Prodi
        recs = StudentRecommendation.objects.filter(student=student).order_by('rank')[:5]
        recs_list = [{
            'rank': r.rank,
            'nama': r.prodi.nama,
            'fakultas': r.prodi.fakultas,
            'percentage': r.match_percentage,
            'alasan': r.alasan_kecocokan,
            'career_gap': r.prodi.career_gap,
            'sumber': r.prodi.sumber_resmi_url,
        } for r in recs]

        # Roadmap
        roadmap = CareerRoadmap.objects.filter(student=student).first()
        roadmap_data = {
            'target_prodi': roadmap.target_prodi if roadmap else student.cita_cita,
            'tahun_1': roadmap.tahun_1 if roadmap else '',
            'tahun_2': roadmap.tahun_2 if roadmap else '',
            'tahun_3': roadmap.tahun_3 if roadmap else '',
            'tahun_4': roadmap.tahun_4 if roadmap else '',
        }

        # Catatan BK
        notes = CatatanKonseling.objects.filter(student=student).values('id', 'catatan', 'rekomendasi_jalur', 'status_validasi', 'created_at')

        return Response({
            'profile': {
                'id': student.id,
                'nama': student.user.full_name or student.user.username,
                'nisn': student.nisn,
                'kelas': student.kelas,
                'minat_awal': student.minat_awal,
                'cita_cita': student.cita_cita,
            },
            'rapor': {
                'items': rapor_list,
                'grand_average': grand_avg
            },
            'riasec': riasec_data,
            'recommendations': recs_list,
            'roadmap': roadmap_data,
            'notes': list(notes)
        })


class BKSaveNoteAPIView(APIView):
    permission_classes = [IsBKOrAdminRole]
    def post(self, request):
        student_id = request.data.get('student_id')
        catatan_text = request.data.get('catatan', '').strip()
        jalur = request.data.get('rekomendasi_jalur', 'SNBP & UTBK-SNBT')

        student = StudentProfile.objects.filter(id=student_id).first()
        if not student:
            return Response({'error': 'Siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        # Temukan akun Guru BK
        guru_user = request.user if (request.user.is_authenticated and request.user.role == 'bk') else User.objects.filter(role='bk').first()

        note = CatatanKonseling.objects.create(
            guru_bk=guru_user,
            student=student,
            catatan=catatan_text,
            rekomendasi_jalur=jalur,
            status_validasi='Catatan Disimpan'
        )

        return Response({
            'success': True,
            'message': f'Catatan konseling untuk {student.user.full_name} berhasil disimpan!',
            'note_id': note.id
        })
