from django.db import models
from accounts.models import StudentProfile
from career.models import ProgramStudi

class StudentRecommendation(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='recommendations')
    prodi = models.ForeignKey(ProgramStudi, on_delete=models.CASCADE)
    rank = models.IntegerField(default=1) # Urutan 1 s.d. 5
    match_percentage = models.FloatField(default=90.0)
    alasan_kecocokan = models.TextField(blank=True)
    analisis_mapel = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['rank']
        unique_together = ('student', 'rank')

    def __str__(self):
        return f"#{self.rank} {self.prodi.nama} ({self.match_percentage}%) - {self.student.user.full_name}"


class CareerRoadmap(models.Model):
    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE, related_name='roadmap')
    target_prodi = models.CharField(max_length=150, default='Teknik Informatika')
    tahun_1 = models.TextField(default="Adaptasi perkuliahan dasar, penguasaan Algoritma & Pemrograman dasar (Python/C++), Matematika Diskrit, serta aktif berpartisipasi di komunitas teknologi/robotik kampus.")
    tahun_2 = models.TextField(default="Pendalaman Struktur Data, Basis Data, Rekayasa Perangkat Lunak, dan mulai menyusun proyek portofolio aplikasi web/mobile atau riset lab.")
    tahun_3 = models.TextField(default="Mengikuti program Magang MBKM di perusahaan teknologi/BUMN, sertifikasi kompetensi industri (Cloud/AI/Dev), serta publikasi capstone project.")
    tahun_4 = models.TextField(default="Penyelesaian Tugas Akhir / Skripsi yang relevan dengan tren industri digital, persiapan berkas rekrutmen profesional, dan transisi karier ke dunia kerja.")
    is_edited_by_student = models.BooleanField(default=False)
    status_review_bk = models.CharField(max_length=50, default='Draf Tersimpan')
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Roadmap Karier: {self.student.user.full_name} ({self.target_prodi})"
