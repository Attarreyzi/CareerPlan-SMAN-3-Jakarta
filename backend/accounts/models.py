from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('siswa', 'Siswa Kelas XII'),
        ('bk', 'Guru BK'),
        ('admin', 'Administrator'),
    )
    role = models.CharField(max_length=10, choices=ROLE_CHOICES, default='siswa')
    full_name = models.CharField(max_length=150, blank=True)

    def save(self, *args, **kwargs):
        if not self.full_name:
            self.full_name = f"{self.first_name} {self.last_name}".strip() or self.username
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    nisn = models.CharField(max_length=20, unique=True)
    kelas = models.CharField(max_length=30, default='XII MIPA 1')
    is_activated = models.BooleanField(default=False)
    default_password = models.CharField(max_length=50, blank=True, help_text="Password awal dari sistem sebelum diaktivasi")
    minat_awal = models.CharField(max_length=100, default='Teknologi & Komputasi')
    cita_cita = models.CharField(max_length=150, default='Software Engineer')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.full_name or self.user.username} - {self.kelas} ({self.nisn})"


class TeacherBKProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='bk_profile')
    nip = models.CharField(max_length=35, unique=True)
    jabatan = models.CharField(max_length=100, default='Guru Bimbingan Konseling Kelas XII')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.full_name or self.user.username} - NIP: {self.nip}"
