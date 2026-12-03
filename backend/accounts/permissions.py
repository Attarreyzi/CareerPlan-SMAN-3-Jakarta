from rest_framework.permissions import BasePermission
from rest_framework.exceptions import NotAuthenticated, PermissionDenied
from .models import StudentProfile


class IsAdminRole(BasePermission):
    """Hanya mengizinkan pengguna dengan role 'admin' yang sudah login."""

    message = 'Akses ditolak. Fitur ini hanya untuk Administrator.'

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'role', None) == 'admin'
        )


class IsBKOrAdminRole(BasePermission):
    """Hanya mengizinkan pengguna dengan role 'bk' atau 'admin' yang sudah login."""

    message = 'Akses ditolak. Fitur ini hanya untuk Guru BK atau Administrator.'

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and getattr(request.user, 'role', None) in ('bk', 'admin')
        )


class IsAdminOrReadOnly(BasePermission):
    """Membaca data diperbolehkan untuk user terautentikasi, tetapi ubah/hapus hanya untuk Administrator."""

    message = 'Akses ditolak. Hanya Administrator yang dapat mengubah atau menghapus data master.'

    def has_permission(self, request, view):
        if not (request.user and request.user.is_authenticated):
            return False
        if request.method in ('GET', 'HEAD', 'OPTIONS'):
            return True
        return getattr(request.user, 'role', None) == 'admin'


def resolve_authorized_student_profile(request, raw_student_id=None):
    """
    Mengambil StudentProfile secara aman berdasarkan user yang sedang login:
    - Siswa hanya boleh mengakses profil miliknya sendiri (menolak IDOR).
    - Guru BK & Admin dapat mengakses student_id target atau default ke siswa pertama.
    """
    user = getattr(request, 'user', None)
    if not user or not user.is_authenticated:
        raise NotAuthenticated('Autentikasi diperlukan. Silakan login terlebih dahulu.')

    role = getattr(user, 'role', None)
    if role == 'siswa':
        sp = getattr(user, 'student_profile', None)
        if not sp:
            raise PermissionDenied('Profil siswa tidak ditemukan untuk akun ini.')
        if raw_student_id is not None and str(raw_student_id).strip() != '':
            try:
                requested_id = int(raw_student_id)
            except (TypeError, ValueError):
                raise PermissionDenied('Parameter student_id tidak valid.')
            if requested_id != sp.id:
                raise PermissionDenied('Anda tidak memiliki izin mengakses data siswa lain.')
        return sp

    if role in ('bk', 'admin'):
        if raw_student_id is not None and str(raw_student_id).strip() != '':
            try:
                return StudentProfile.objects.filter(id=int(raw_student_id)).first()
            except (TypeError, ValueError):
                return None
        return StudentProfile.objects.first()

    raise PermissionDenied('Role akun tidak memiliki akses ke data siswa.')
