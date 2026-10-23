from django.db import models
from accounts.models import StudentProfile

class RiasecQuestion(models.Model):
    RIASEC_TYPES = (
        ('R', 'Realistic (Praktikal & Teknis)'),
        ('I', 'Investigative (Peneliti, Logis & Analitis)'),
        ('A', 'Artistic (Kreatif & Desain)'),
        ('S', 'Social (Membantu & Komunikasi)'),
        ('E', 'Enterprising (Kepemimpinan & Bisnis)'),
        ('C', 'Conventional (Terstruktur & Detail)'),
    )

    nomor = models.IntegerField(unique=True)
    riasec_type = models.CharField(max_length=1, choices=RIASEC_TYPES)
    teks = models.CharField(max_length=255)
    deskripsi_tipe = models.CharField(max_length=100, blank=True)

    class Meta:
        ordering = ['nomor']

    def __str__(self):
        return f"Soal #{self.nomor} [{self.riasec_type}]: {self.teks}"


class RiasecStudentResult(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='riasec_results')
    score_r = models.IntegerField(default=0)
    score_i = models.IntegerField(default=0)
    score_a = models.IntegerField(default=0)
    score_s = models.IntegerField(default=0)
    score_e = models.IntegerField(default=0)
    score_c = models.IntegerField(default=0)
    primary_code = models.CharField(max_length=10, blank=True, help_text="Contoh: IRC (Investigative, Realistic, Conventional)")
    summary_text = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_code(self):
        scores = [
            ('R', self.score_r),
            ('I', self.score_i),
            ('A', self.score_a),
            ('S', self.score_s),
            ('E', self.score_e),
            ('C', self.score_c),
        ]
        scores.sort(key=lambda x: x[1], reverse=True)
        self.primary_code = "".join([s[0] for s in scores[:3]])
        return self.primary_code

    def save(self, *args, **kwargs):
        if not self.primary_code:
            self.calculate_code()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.student.user.full_name} - Kode RIASEC: {self.primary_code}"
