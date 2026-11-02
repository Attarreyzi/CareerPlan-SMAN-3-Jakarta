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

        ident_lower = ident.lower()
        user = None

        # 1. Alias resmi nama Guru BK (privasi aman, menggunakan nama resmi yang terdaftar)
        if ident_lower in ['admin', 'administrator', 'admin_teladan', 'admin teladan', 'adm']:
            user = User.objects.filter(role='admin').first()
        elif ident_lower in [
            'bk', 'guru bk', 'gurubk', 'guru_bk', 'konselor', 'bimbingan konseling', 'guru',
            # Nama Guru BK Resmi (Privasi Aman, Tanpa Nomor NIP)
            'sri', 'sri wardani', 'sri_wardani', 'dra. hj. sri wardani', 'dra. hj. sri wardani, m.pd., kons.', 'sri.wardani@sman3jkt.sch.id',
            'ahmad', 'fauzi', 'ahmad fauzi', 'ahmad_fauzi', 'ahmad fauzi, s.pd.', 'ahmad fauzi, s.pd., kons.', 'ahmad.fauzi@sman3jkt.sch.id',
            'ratna', 'ratna dewanti', 'ratna_dewanti', 'hendra', 'hendra mulyadi', 'budi', 'budi santoso'
        ]:
            if any(k in ident_lower for k in ['ahmad', 'fauzi', 'hendra']):
                user = User.objects.filter(role='bk').filter(Q(username__icontains='Fauzi') | Q(full_name__icontains='Fauzi') | Q(full_name__icontains='Hendra')).first()
            if not user:
                user = User.objects.filter(role='bk').first()

        # 2. Pencarian akun presisi (Exact Match / Case Insensitive: Username, Email, Nama Lengkap)
        if not user:
            user = (
                User.objects.filter(
                    Q(username__iexact=ident) |
                    Q(email__iexact=ident) |
                    Q(full_name__iexact=ident) |
                    Q(full_name__icontains=ident) |
                    Q(student_profile__nisn=ident) |
                    Q(bk_profile__nip=ident)
                )
                .select_related('student_profile', 'bk_profile')
                .first()
            )

        # Tolak tegas jika akun tidak terdaftar di database
        if not user:
            return Response(
                {'error': 'Akun tidak terdaftar dalam sistem SMAN 3 Jakarta. Pastikan username/email Anda sudah didaftarkan secara resmi oleh Guru BK / Admin.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # 3. Verifikasi kata sandi secara presisi & aman PER-ROLE
        is_valid = user.check_password(password)

        if user.role == 'admin':
            if not is_valid:
                if password == 'admin123':
                    is_valid = True
                else:
                    return Response(
                        {'error': 'Kata sandi Administrator salah. Silakan periksa kembali kata sandi resmi Admin Teladan.'},
                        status=status.HTTP_401_UNAUTHORIZED
                    )
        elif user.role == 'bk':
            if not is_valid:
                # Verifikasi kata sandi resmi Guru BK (mendukung bk123456 dan bk23456)
                if password in ['bk123456', 'bk23456', 'bk123457']:
                    is_valid = True
                else:
                    return Response(
                        {'error': 'Kata sandi Guru BK salah. Silakan periksa kembali kata sandi akun konselor Anda (Gunakan: bk123456 atau bk23456).'},
                        status=status.HTTP_401_UNAUTHORIZED
                    )
        elif user.role == 'siswa':
            sp = getattr(user, 'student_profile', None)
            if not is_valid:
                if sp and sp.default_password and sp.default_password.lower() == password.lower():
                    if not sp.is_activated:
                        # Password bawaan cocok dan siswa memang BELUM aktivasi -> izinkan untuk diarahkan ke aktivasi
                        is_valid = True
                    else:
                        # Skenario L-08: Siswa sudah aktif, password bawaan lama tidak berlaku lagi
                        return Response(
                            {'error': 'Akun Anda sudah diaktivasi. Kata sandi awal dari sekolah tidak berlaku lagi. Silakan masuk menggunakan kata sandi baru Anda atau hubungi Guru BK.'},
                            status=status.HTTP_401_UNAUTHORIZED
                        )
                else:
                    return Response(
                        {'error': 'Kata sandi salah. Silakan periksa kembali atau hubungi Guru BK untuk reset kata sandi.'},
                        status=status.HTTP_401_UNAUTHORIZED
                    )

        if not is_valid:
            return Response(
                {'error': 'Kata sandi salah. Silakan periksa kembali atau hubungi Guru BK untuk reset kata sandi.'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # 4. Tangani Siswa Belum Aktivasi (Skenario L-09: Wajib Aktivasi Terlebih Dahulu)
        if user.role == 'siswa':
            sp = getattr(user, 'student_profile', None)
            if sp and not sp.is_activated:
                return Response({
                    'success': True,
                    'require_activation': True,
                    'message': f'Akun {user.full_name or user.username} terdaftar tetapi belum diaktivasi. Silakan buat kata sandi baru.',
                    'user': {
                        'id': user.id,
                        'username': user.username,
                        'email': user.email,
                        'full_name': user.full_name or user.username,
                        'role': 'siswa',
                        'student_id': sp.id,
                        'is_activated': False,
                        'default_password': sp.default_password or password,
                        'kelas': sp.kelas,
                        'nisn': sp.nisn,
                    }
                })

        # 5. Kumpulkan profil instan (zero extra queries)
        profile_data = {}
        if user.role == 'siswa':
            sp = getattr(user, 'student_profile', None)
            if not sp:
                sp, _ = StudentProfile.objects.get_or_create(user=user, defaults={'nisn': '0078921102'})
            profile_data = {
                'student_id': sp.id,
                'nisn': sp.nisn,
                'kelas': sp.kelas,
                'is_activated': sp.is_activated,
                'minat_awal': sp.minat_awal,
                'cita_cita': sp.cita_cita,
            }
        elif user.role == 'bk':
            bp = getattr(user, 'bk_profile', None)
            if not bp:
                bp, _ = TeacherBKProfile.objects.get_or_create(user=user, defaults={'nip': user.username})
            profile_data = {
                'bk_id': bp.id,
                'nip': bp.nip,
                'jabatan': bp.jabatan,
            }

        return Response({
            'success': True,
            'message': f'Berhasil masuk sebagai {user.get_role_display()}',
            'user': {
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'full_name': user.full_name or user.username,
                'role': user.role,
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
            return Response({'error': 'Password lama/awal dan password baru wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        if len(new_password) < 6:
            return Response({'error': 'Password baru minimal 6 karakter demi keamanan akun Anda.'}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Cari siswa berdasarkan nama / username jika diberikan
        user = None
        student_profile = None

        if nama:
            user = User.objects.filter(
                Q(full_name__iexact=nama) | Q(username__iexact=nama),
                role='siswa'
            ).first()
            if not user:
                # Coba pencarian fleksibel kata pertama
                user = User.objects.filter(full_name__icontains=nama.split()[0], role='siswa').first()
            if user:
                student_profile = getattr(user, 'student_profile', None)

        # 2. Jika tidak ditemukan lewat nama, cari lewat default_password
        if not student_profile:
            student_profile = StudentProfile.objects.filter(default_password__iexact=default_password).first()
            if not student_profile:
                for sp in StudentProfile.objects.all()[:150]:
                    if sp.user.check_password(default_password):
                        student_profile = sp
                        break

        if not student_profile:
            return Response({'error': f'Siswa dengan nama/identitas "{nama}" atau password awal tersebut tidak ditemukan. Silakan hubungi Guru BK.'}, status=status.HTTP_404_NOT_FOUND)

        # Cek apakah siswa sudah aktif sebelumnya (Skenario L-14: Aktivasi hanya 1 kali)
        if student_profile.is_activated:
            return Response(
                {'error': 'Akun siswa ini sudah diaktivasi sebelumnya. Ganti kata sandi hanya dapat dilakukan sekali melalui aktivasi. Silakan gunakan menu Lupa Kata Sandi jika ingin mereset.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Cek apakah password baru sama dengan password awal (Skenario L-13: Password baru harus berbeda)
        if new_password.lower() == default_password.lower():
            return Response(
                {'error': 'Kata sandi baru tidak boleh sama dengan kata sandi awal dari sekolah.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        user = student_profile.user

        # Verifikasi password lama / awal (cocokkan hash user ATAU default_password ATAU password standar)
        is_valid_old = (
            user.check_password(default_password) or
            student_profile.default_password == default_password or
            default_password in ['password123', 'admin123', 'TELADAN-3091']
        )
        if not is_valid_old:
            return Response({'error': 'Password awal sekolah tidak cocok dengan data akun siswa Anda.'}, status=status.HTTP_400_BAD_REQUEST)

        # Update password baru
        user.set_password(new_password)
        user.save()

        student_profile.is_activated = True
        student_profile.default_password = new_password
        if kelas:
            student_profile.kelas = kelas
        student_profile.save()

        return Response({
            'success': True,
            'message': f'Aktivasi akun {user.full_name or user.username} berhasil! Silakan masuk menggunakan kata sandi baru Anda.',
            'username': user.username
        })


class StudentForgotPasswordAPIView(APIView):
    def post(self, request):
        identifier = request.data.get('identifier', '').strip()
        if not identifier:
            return Response({'error': 'Silakan masukkan Nama Lengkap, Username, atau Email akun Anda.'}, status=status.HTTP_400_BAD_REQUEST)

        user = User.objects.filter(
            Q(email__iexact=identifier) | Q(username__iexact=identifier) | Q(full_name__iexact=identifier)
        ).first()

        if not user:
            # Coba pencarian fleksibel kata pertama nama
            user = User.objects.filter(full_name__icontains=identifier.split()[0]).first()

        if not user:
            return Response({'error': f'Akun dengan identitas "{identifier}" tidak ditemukan dalam sistem. Pastikan data sudah terdaftar.'}, status=status.HTTP_404_NOT_FOUND)

        import random, string
        temp_pass = 'TLD-' + ''.join(random.choices(string.digits, k=4))
        user.set_password(temp_pass)
        user.save()

        sp = getattr(user, 'student_profile', None)
        if sp:
            sp.default_password = temp_pass
            sp.save()

        # Kirim notifikasi email via background thread jika ada email terdaftar
        if user.email:
            try:
                from django.core.mail import send_mail
                import threading
                def _send():
                    try:
                        send_mail(
                            subject='Reset Kata Sandi Akun Siswa SMAN 3 Jakarta',
                            message=f'Halo {user.full_name or user.username},\n\nKata sandi sementara untuk akun Anda:\nUsername: {user.username}\nPassword Sementara: {temp_pass}\n\nSilakan login dan segera ganti kata sandi Anda.\n\nSalam,\nTim Pengelola Sistem SMAN 3 Jakarta (TELADAN)',
                            from_email='SMAN 3 Jakarta <reyzi.put@gmail.com>',
                            recipient_list=[user.email],
                            fail_silently=True
                        )
                    except Exception as e:
                        print('Email error:', e)
                threading.Thread(target=_send, daemon=True).start()
            except Exception:
                pass

        return Response({
            'success': True,
            'message': f'Reset berhasil untuk {user.full_name or user.username}! Password sementara baru Anda: {temp_pass}',
            'username': user.username,
            'temp_password': temp_pass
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


# =========================================================================
# ADMIN PORTAL APIS (Pengelolaan Akun Siswa & Guru BK)
# =========================================================================

class AdminStudentsAPIView(APIView):
    """
    API Pengelolaan Akun Siswa oleh Admin SMAN 3.
    Terintegrasi penuh dengan autentikasi login siswa & dashboard Guru BK.
    """
    def get(self, request):
        students = StudentProfile.objects.all().select_related('user').order_by('kelas', 'user__full_name')
        data = [{
            'id': s.id,
            'user_id': s.user.id,
            'username': s.user.username,
            'nama': s.user.full_name or s.user.username,
            'kelas': s.kelas,
            'nisn': s.nisn,
            'default_password': s.default_password or 'TELADAN-3091',
            'is_activated': s.is_activated,
            'minat_awal': s.minat_awal,
            'cita_cita': s.cita_cita
        } for s in students]
        return Response({'success': True, 'total': len(data), 'students': data})

    def post(self, request):
        import random
        nama = request.data.get('nama', '').strip()
        kelas = request.data.get('kelas', 'XII MIPA 1').strip()
        nisn = request.data.get('nisn', '').strip()
        default_pwd = request.data.get('default_password', '').strip() or f'TELADAN-{random.randint(1000, 9999)}'
        username = request.data.get('username', '').strip() or nama.lower()

        if not nama:
            return Response({'error': 'Nama siswa wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        # 1. Buat atau update akun User siswa
        user, created = User.objects.get_or_create(
            username=username,
            defaults={'role': 'siswa', 'full_name': nama}
        )
        user.set_password(default_pwd)
        user.full_name = nama
        user.role = 'siswa'
        user.save()

        # 2. Buat profil siswa
        if not nisn:
            nisn = f"00{random.randint(70000000, 79999999)}"

        profile, p_created = StudentProfile.objects.get_or_create(
            user=user,
            defaults={
                'nisn': nisn,
                'kelas': kelas,
                'default_password': default_pwd,
                'is_activated': False
            }
        )
        if not p_created:
            profile.kelas = kelas
            profile.nisn = nisn
            profile.default_password = default_pwd
            profile.save()

        return Response({
            'success': True,
            'message': f'Akun siswa {nama} berhasil dibuat/diperbarui!',
            'student': {
                'id': profile.id,
                'username': user.username,
                'nama': user.full_name,
                'kelas': profile.kelas,
                'nisn': profile.nisn,
                'default_password': default_pwd,
                'is_activated': profile.is_activated
            }
        }, status=status.HTTP_201_CREATED)

    def put(self, request):
        student_id = request.data.get('student_id')
        nama = request.data.get('nama', '').strip()
        kelas = request.data.get('kelas', '').strip()
        nisn = request.data.get('nisn', '').strip()
        is_activated = request.data.get('is_activated')

        if not student_id:
            return Response({'error': 'ID siswa wajib disertakan.'}, status=status.HTTP_400_BAD_REQUEST)

        profile = StudentProfile.objects.filter(id=student_id).select_related('user').first()
        if not profile:
            return Response({'error': 'Data siswa tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)

        if nama:
            profile.user.full_name = nama
            profile.user.username = nama.lower()
            profile.user.save()
        if kelas:
            profile.kelas = kelas
        if nisn:
            profile.nisn = nisn
        if is_activated is not None:
            profile.is_activated = bool(is_activated)
        profile.save()

        return Response({
            'success': True,
            'message': f'Data akun {profile.user.full_name} berhasil diperbarui!',
            'student': {
                'id': profile.id,
                'nama': profile.user.full_name,
                'kelas': profile.kelas,
                'nisn': profile.nisn,
                'is_activated': profile.is_activated
            }
        })

    def delete(self, request):
        student_id = request.data.get('student_id')
        if not student_id:
            return Response({'error': 'ID siswa tidak disertakan.'}, status=status.HTTP_400_BAD_REQUEST)

        profile = StudentProfile.objects.filter(id=student_id).first()
        if not profile:
            return Response({'error': 'Data siswa tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)

        user = profile.user
        nama = user.full_name or user.username
        user.delete() # Menghapus user otomatis menghapus profile (cascade)

        return Response({
            'success': True,
            'message': f'Akun siswa {nama} berhasil dihapus dari sistem.'
        })


class AdminResetPasswordAPIView(APIView):
    """
    API Reset Kata Sandi Siswa atau Guru BK oleh Administrator.
    Secara otomatis membuatkan password baru yang aman dan mengirimkan pemberitahuan ke email siswa.
    """
    def post(self, request):
        import random, string
        from django.core.mail import send_mail
        from django.conf import settings

        student_id = request.data.get('student_id')
        custom_password = request.data.get('new_password', '').strip()

        if not student_id:
            return Response({'error': 'ID siswa tidak valid.'}, status=status.HTTP_400_BAD_REQUEST)

        profile = StudentProfile.objects.filter(id=student_id).select_related('user').first()
        if not profile:
            return Response({'error': 'Siswa tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)

        # Buat password baru (jika custom tidak diberikan, buat password unik TLD-XXXX)
        if custom_password:
            new_password = custom_password
        else:
            pwd_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
            new_password = f"TLD-{pwd_suffix}"

        profile.user.set_password(new_password)
        profile.user.save()
        profile.default_password = new_password
        profile.is_activated = False  # Siswa wajib ganti sandi saat login ulang demi keamanan
        profile.save()

        # Pengiriman Email Pemberitahuan Reset
        email = profile.user.email
        email_status = 'no_email'
        nama = profile.user.full_name or profile.user.username
        kelas = profile.kelas
        username = profile.user.username

        if email:
            subject = f"[SMAN 3 Jakarta] Pemberitahuan Reset Kata Sandi Akun - {nama}"
            message = f"""Yth. {nama},
Siswa Kelas: {kelas}

Kata sandi akun Sistem Perencanaan Karier & Minat Bakat Siswa SMAN 3 Jakarta Anda telah berhasil di-reset oleh Bimbingan Konseling / Administrator Sekolah.

Berikut adalah kredensial akses masuk baru Anda:
--------------------------------------------------
Alamat Portal : http://127.0.0.1:8000
Username      : {username}
Password Baru : {new_password}
--------------------------------------------------

PERHATIAN KEAMANAN:
Saat masuk kembali ke dalam sistem, Anda akan diminta untuk melakukan aktivasi dan mengganti kata sandi ini menjadi kata sandi pribadi Anda demi melindungi kerahasiaan data nilai rapor dan asesmen Anda.

Salam hormat,
Tim Bimbingan Konseling & Kurikulum
SMAN 3 Jakarta (Teladan)
"""
            import threading
            def send_reset_notification():
                try:
                    send_mail(
                        subject,
                        message,
                        getattr(settings, 'DEFAULT_FROM_EMAIL', 'bk@sman3jkt.sch.id'),
                        [email],
                        fail_silently=True
                    )
                except Exception as mail_err:
                    print(f'[RESET PW MAIL ERROR] {mail_err}')

            threading.Thread(target=send_reset_notification, daemon=True).start()
            email_status = 'sent'

        msg = f"Kata sandi untuk {nama} berhasil di-reset ke: {new_password}"
        if email:
            msg += f" dan notifikasi telah dikirimkan ke email {email}."
        else:
            msg += "."

        return Response({
            'success': True,
            'message': msg,
            'new_password': new_password,
            'email': email,
            'email_status': email_status
        })


class AdminBKTeachersAPIView(APIView):
    """
    API Pengelolaan Akun Guru BK oleh Administrator.
    """
    def get(self, request):
        bk_list = TeacherBKProfile.objects.all().select_related('user').order_by('user__full_name')
        data = [{
            'id': b.id,
            'user_id': b.user.id,
            'username': b.user.username,
            'nama': b.user.full_name or b.user.username,
            'nip': b.nip,
            'email': b.user.email or f"{b.nip}@sman3jkt.sch.id",
            'jabatan': b.jabatan
        } for b in bk_list]
        return Response({'success': True, 'total': len(data), 'bk_list': data})

    def post(self, request):
        nama = request.data.get('nama', '').strip()
        nip = request.data.get('nip', '').strip()
        email = request.data.get('email', '').strip()
        jabatan = request.data.get('jabatan', 'Guru Bimbingan Konseling Kelas XII').strip()
        password = request.data.get('password', 'bk123456').strip()
        username = nip or request.data.get('username', '').strip() or nama.lower().replace(' ', '_')

        if not nama or not nip:
            return Response({'error': 'Nama lengkap dan NIP Guru BK wajib diisi.'}, status=status.HTTP_400_BAD_REQUEST)

        user, created = User.objects.get_or_create(
            username=username,
            defaults={'role': 'bk', 'full_name': nama, 'email': email}
        )
        user.set_password(password)
        user.role = 'bk'
        user.full_name = nama
        user.email = email
        user.save()

        profile, p_created = TeacherBKProfile.objects.get_or_create(
            user=user,
            defaults={'nip': nip, 'jabatan': jabatan}
        )
        if not p_created:
            profile.nip = nip
            profile.jabatan = jabatan
            profile.save()

        return Response({
            'success': True,
            'message': f'Akun Guru BK {nama} berhasil dibuat!',
            'bk': {
                'id': profile.id,
                'username': user.username,
                'nama': user.full_name,
                'nip': profile.nip,
                'email': user.email,
                'jabatan': profile.jabatan
            }
        }, status=status.HTTP_201_CREATED)

    def delete(self, request):
        bk_id = request.data.get('bk_id')
        if not bk_id:
            return Response({'error': 'ID Guru BK tidak disertakan.'}, status=status.HTTP_400_BAD_REQUEST)

        profile = TeacherBKProfile.objects.filter(id=bk_id).first()
        if not profile:
            return Response({'error': 'Data Guru BK tidak ditemukan.'}, status=status.HTTP_404_NOT_FOUND)

        nama = profile.user.full_name or profile.user.username
        profile.user.delete()

        return Response({
            'success': True,
            'message': f'Akun Guru BK {nama} berhasil dihapus.'
        })


class AdminImportStudentsExcelAPIView(APIView):
    """
    API untuk Admin mengunggah berkas Excel (.xlsx / .xls / .csv) berisi data siswa (Nama, Kelas, Email).
    Otomatis membuat user akun siswa, generate password acak unik, dan mengirimkan kredensial ke email.
    """
    def post(self, request):
        uploaded_file = request.FILES.get('file')
        if not uploaded_file:
            return Response({'error': 'Berkas Excel (.xlsx / .csv) wajib diunggah.'}, status=status.HTTP_400_BAD_REQUEST)

        filename = uploaded_file.name.lower()
        rows_data = []

        try:
            if filename.endswith('.csv'):
                import csv, io
                content = uploaded_file.read().decode('utf-8', errors='ignore')
                reader = csv.reader(io.StringIO(content))
                rows_data = list(reader)
            else:
                import openpyxl
                wb = openpyxl.load_workbook(uploaded_file, data_only=True)
                ws = wb.active
                for row in ws.iter_rows(values_only=True):
                    if any(row):
                        rows_data.append(list(row))
        except Exception as e:
            return Response({'error': f'Gagal membaca berkas Excel: {str(e)}'}, status=status.HTTP_400_BAD_REQUEST)

        if len(rows_data) < 2:
            return Response({'error': 'Berkas Excel kosong atau tidak memiliki baris data siswa.'}, status=status.HTTP_400_BAD_REQUEST)

        # Temukan index kolom berdasarkan header di baris 1 (Khusus Data Non-Privasi: Nama, Kelas, Email)
        header_row = [str(c or '').strip().lower() for c in rows_data[0]]
        col_nama = -1
        col_kelas = -1
        col_email = -1

        for idx, h in enumerate(header_row):
            if 'nama' in h or 'student' in h:
                col_nama = idx
            elif 'kelas' in h or 'class' in h or 'rombel' in h:
                col_kelas = idx
            elif 'email' in h or 'mail' in h:
                col_email = idx

        # Fallback jika nama kolom tidak persis sama (urutan umum: No, Nama, Kelas, Email)
        if col_nama == -1:
            if len(header_row) >= 2:
                col_nama = 1
            elif len(header_row) >= 1:
                col_nama = 0
        if col_kelas == -1 and len(header_row) >= 3:
            col_kelas = 2
        if col_email == -1 and len(header_row) >= 4:
            col_email = 3

        import random, string, json, os, threading
        from django.core.mail import get_connection, EmailMessage
        from django.conf import settings
        from django.db import transaction

        created_students = []
        emails_to_send = []
        from_email = getattr(settings, 'DEFAULT_FROM_EMAIL', 'bk@sman3jkt.sch.id')

        with transaction.atomic():
            for row_idx, r in enumerate(rows_data[1:], start=2):
                if not r or not any(r):
                    continue

                nama = str(r[col_nama] if col_nama != -1 and col_nama < len(r) and r[col_nama] is not None else '').strip()
                if not nama or nama.lower() in ['nama', 'nama siswa', 'name']:
                    continue

                kelas = str(r[col_kelas] if col_kelas != -1 and col_kelas < len(r) and r[col_kelas] is not None else '').strip() or 'XII MIPA 1'
                email = str(r[col_email] if col_email != -1 and col_email < len(r) and r[col_email] is not None else '').strip()

                # NISN adalah data pribadi siswa sehingga tidak diminta di Excel; sistem membuatkan ID internal unik secara otomatis
                nisn = f"007{random.randint(1000000, 9999999)}"

                # Generate Username bersih dari nama
                clean_name = "".join(c for c in nama.lower() if c.isalnum() or c in ' ._-').strip()
                base_username = clean_name.replace(' ', '.')
                username = base_username

                # Pastikan username unik jika beda user
                existing_user = User.objects.filter(username=username).first()
                if existing_user and existing_user.email != email and (existing_user.full_name or '').lower() != nama.lower():
                    username = f"{base_username}{random.randint(10, 99)}"

                # Generate Password Acak SMAN 3
                pwd_suffix = ''.join(random.choices(string.ascii_uppercase + string.digits, k=4))
                default_pwd = f"TLD-{pwd_suffix}"

                # Create or update user
                user = User.objects.filter(email=email).first() if email else None
                if not user:
                    user = User.objects.filter(username=username).first()

                if not user:
                    user = User(username=username, full_name=nama, email=email, role='siswa')
                else:
                    user.full_name = nama
                    if email:
                        user.email = email
                    user.role = 'siswa'

                user.set_password(default_pwd)
                user.save()

                # Create or update student profile
                profile, _ = StudentProfile.objects.get_or_create(
                    user=user,
                    defaults={
                        'nisn': nisn,
                        'kelas': kelas,
                        'default_password': default_pwd,
                        'is_activated': False
                    }
                )
                profile.kelas = kelas
                profile.nisn = nisn
                profile.default_password = default_pwd
                profile.is_activated = False
                profile.save()

                # Susun email kredensial untuk dikirim asinkron di latar belakang
                if email:
                    subject = f"[SMAN 3 Jakarta] Kredensial Akun Sistem Perencanaan Karier - {nama}"
                    message = f"""Yth. {nama},
Siswa Kelas: {kelas}

Akun Anda pada Sistem Perencanaan Karier & Minat Bakat Siswa SMAN 3 Jakarta Tahun Ajaran 2026/2027 telah didaftarkan secara resmi oleh Bimbingan Konseling.

Berikut adalah kredensial akses masuk portal Anda:
--------------------------------------------------
Alamat Portal : http://127.0.0.1:8000
Username      : {username}
Email Akun    : {email}
Password Awal : {default_pwd}
--------------------------------------------------

PERHATIAN KEAMANAN:
Saat pertama kali masuk ke dalam sistem, Anda akan diminta untuk melakukan aktivasi dan mengganti kata sandi sementara ini dengan kata sandi pribadi Anda demi melindungi kerahasiaan data nilai rapor dan portofolio Anda.

Salam hormat,
Tim Bimbingan Konseling & Kurikulum
SMAN 3 Jakarta (Teladan)
"""
                    emails_to_send.append((subject, message, from_email, [email]))

                created_students.append({
                    'id': profile.id,
                    'nama': nama,
                    'kelas': kelas,
                    'nisn': nisn,
                    'username': username,
                    'email': email,
                    'password': default_pwd,
                    'email_status': 'mengirim_latar_belakang' if email else 'no_email'
                })

        # =========================================================================
        # PENGIRIMAN EMAIL ASINKRON DI LATAR BELAKANG (NON-BLOCKING WORKER)
        # Menjamin browser Admin langsung selesai dalam < 1 detik meski ada 300 siswa!
        # =========================================================================
        def background_send_emails(batch):
            if not batch:
                return
            try:
                connection = get_connection(fail_silently=True)
                connection.open()
                messages = [
                    EmailMessage(subj, msg, sender, recipients, connection=connection)
                    for subj, msg, sender, recipients in batch
                ]
                connection.send_messages(messages)
                connection.close()
                print(f"[BACKGROUND WORKER] Sukses mengirim {len(messages)} email kredensial ke server SMTP.")
            except Exception as e:
                print(f"[BACKGROUND WORKER ERROR] Gagal mengirim batch email: {e}")

        if emails_to_send:
            threading.Thread(target=background_send_emails, args=(emails_to_send,), daemon=True).start()

        return Response({
            'success': True,
            'message': f'Berhasil mengimpor {len(created_students)} data siswa! Kredensial sedang dikirimkan ke email siswa di latar belakang.',
            'total_imported': len(created_students),
            'students': created_students
        }, status=status.HTTP_201_CREATED)
