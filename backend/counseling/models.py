from django.db import models
from accounts.models import User, StudentProfile

class CatatanKonseling(models.Model):
    guru_bk = models.ForeignKey(User, on_delete=models.CASCADE, related_name='catatan_diberikan')
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='catatan_konseling')
    catatan = models.TextField(help_text="Masukan dan evaluasi rencana studi dari Guru BK")
    rekomendasi_jalur = models.CharField(max_length=100, default='SNBP & UTBK-SNBT')
    status_validasi = models.CharField(max_length=50, default='Sudah Diverifikasi BK')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"Catatan BK untuk {self.student.user.full_name} ({self.created_at.strftime('%d/%m/%Y')})"
