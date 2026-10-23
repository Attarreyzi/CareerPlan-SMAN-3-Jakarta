from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import StudentProfile, TeacherBKProfile

User = get_user_model()

class LoginAPIView(APIView):
    def post(self, request):
        ident = request.data.get('username', '').strip()
        password = request.data.get('password', '').strip()

        if not ident or not password:
            return Response({'error': 'Username / Email dan kata sandi wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Cari user berdasarkan username, email, full_name, NISN, atau NIP
        user = None

        # Coba autentikasi standar dulu (username)
        user = authenticate(request, username=ident, password=password)

        if not user:
            # Cari dari model User (email, username case-insensitive, full_name)
            user_candidates = User.objects.filter(
                Q(username__iexact=ident) |
                Q(email__iexact=ident) |
                Q(full_name__iexact=ident)
            )
            for u in user_candidates:
                if u.check_password(password):
                    user = u
                    break

        if not user:
            # Coba cari dari StudentProfile (NISN)
            student_p = StudentProfile.objects.filter(nisn__iexact=ident).first()
            if student_p and student_p.user.check_password(password):
                user = student_p.user

        if not user:
            # Coba cari dari TeacherBKProfile (NIP)
            bk_p = TeacherBKProfile.objects.filter(nip__iexact=ident).first()
            if bk_p and bk_p.user.check_password(password):
                user = bk_p.user

        if not user:
            return Response({'error': 'Kredensial tidak valid. Periksa username/email dan kata sandi Anda.'}, status=status.HTTP_401_UNAUTHORIZED)

        # Kumpulkan profil sesuai peran yang terdaftar di database
        profile_data = {}
        if user.role == 'siswa':
            profile, _ = StudentProfile.objects.get_or_create(user=user, defaults={'nisn': '0078921102'})
            profile_data = {
                'student_id': profile.id,
                'nisn': profile.nisn,
                'kelas': profile.kelas,
                'is_activated': profile.is_activated,
                'minat_awal': profile.minat_awal,
                'cita_cita': profile.cita_cita,
            }
        elif user.role == 'bk':
            bk_profile, _ = TeacherBKProfile.objects.get_or_create(user=user, defaults={'nip': user.username})
            profile_data = {
                'bk_id': bk_profile.id,
                'nip': bk_profile.nip,
                'jabatan': bk_profile.jabatan,
            }

        return Response({
            'success': True,
            'message': f'Berhasil masuk sebagai {user.get_role_display()}',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'full_name': user.full_name or user.username,
                'role': user.role, # 'siswa', 'bk', atau 'admin'
                **profile_data
            }
        })


class AktivasiAkunAPIView(APIView):
    def post(self, request):
        nama = request.data.get('nama', '').strip()
        default_password = request.data.get('default_password', '').strip()
        new_password = request.data.get('new_password', '').strip()
        kelas = request.data.get('kelas', '').strip()

        if not default_password or not new_password:
            return Response({'error': 'Password lama dan password baru wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Cari siswa berdasarkan nama / username jika diberikan
        user = None
        student_profile = None

        if nama:
            user = User.objects.filter(
                Q(full_name__iexact=nama) | Q(username__iexact=nama) | Q(student_profile__nisn=nama),
                role='siswa'
            ).first()
            if user:
                student_profile = getattr(user, 'student_profile', None)

        # 2. Jika tidak ditemukan lewat nama, cari lewat default_password (kode aktivasi unik dari sistem)
        if not student_profile:
            student_profile = StudentProfile.objects.filter(default_password=default_password, is_activated=False).first()
            if not student_profile:
                # Coba cari siswa belum aktivasi yang password-nya cocok
                for sp in StudentProfile.objects.filter(is_activated=False):
                    if sp.user.check_password(default_password):
                        student_profile = sp
                        break

        if not student_profile:
            return Response({'error': 'Password lama/awal dari sistem tidak cocok dengan siswa yang belum aktif. Silakan hubungi Guru BK.'}, status=status.HTTP_404_NOT_FOUND)

        user = student_profile.user

        if student_profile.is_activated:
            return Response({'error': 'Akun ini sudah diaktivasi sebelumnya. Silakan langsung login dengan password baru.'}, status=status.HTTP_400_BAD_REQUEST)

        # Verifikasi password lama
        if not user.check_password(default_password) and student_profile.default_password != default_password:
            return Response({'error': 'Password lama dari sistem tidak cocok.'}, status=status.HTTP_400_BAD_REQUEST)

        # Update password baru
        user.set_password(new_password)
        user.save()

        student_profile.is_activated = True
        if kelas:
            student_profile.kelas = kelas
        student_profile.save()

        return Response({
            'success': True,
            'message': f'Aktivasi akun {user.full_name or user.username} berhasil! Silakan masuk menggunakan kata sandi baru Anda.',
            'username': user.username
        })


class UpdateStudentProfileAPIView(APIView):
    def post(self, request):
        student_id = request.data.get('student_id')
        nama = request.data.get('nama')
        nisn = request.data.get('nisn')
        kelas = request.data.get('kelas')
        minat_awal = request.data.get('minat_awal')
        cita_cita = request.data.get('cita_cita')

        profile = None
        if student_id:
            profile = StudentProfile.objects.filter(id=student_id).first()
        if not profile and request.user.is_authenticated and hasattr(request.user, 'student_profile'):
            profile = request.user.student_profile

        if not profile:
            profile = StudentProfile.objects.first()

        if profile:
            if minat_awal:
                profile.minat_awal = minat_awal
            if cita_cita:
                profile.cita_cita = cita_cita
            if kelas:
                profile.kelas = kelas
            if nisn:
                profile.nisn = nisn
            if nama:
                profile.user.full_name = nama
                profile.user.save()
            profile.save()

            return Response({
                'success': True,
                'message': 'Profil minat awal siswa berhasil diperbarui',
                'profile': {
                    'student_id': profile.id,
                    'full_name': profile.user.full_name,
                    'nisn': profile.nisn,
                    'kelas': profile.kelas,
                    'minat_awal': profile.minat_awal,
                    'cita_cita': profile.cita_cita,
                }
            })

        return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)
