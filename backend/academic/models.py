from django.db import models
from accounts.models import StudentProfile

class RaporNilai(models.Model):
    MAPEL_CHOICES = (
        ('MTK', 'Matematika'),
        ('FIS', 'Fisika'),
        ('KIM', 'Kimia'),
        ('BIO', 'Biologi'),
        ('TIK', 'Informatika / TIK'),
        ('ENG', 'Bahasa Inggris'),
        ('IND', 'Bahasa Indonesia'),
    )

    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='rapor_scores')
    mapel_code = models.CharField(max_length=10, choices=MAPEL_CHOICES)
    semester_1 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    semester_2 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    semester_3 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    semester_4 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    semester_5 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)

    class Meta:
        unique_together = ('student', 'mapel_code')

    @property
    def mapel_name(self):
        return dict(self.MAPEL_CHOICES).get(self.mapel_code, self.mapel_code)

    @property
    def average_score(self):
        sems = [self.semester_1, self.semester_2, self.semester_3, self.semester_4, self.semester_5]
        valid_sems = [s for s in sems if s > 0]
        if not valid_sems:
            return 0.0
        return round(float(sum(valid_sems)) / len(valid_sems), 1)

    def __str__(self):
        return f"{self.student.user.full_name} - {self.mapel_name}: Avg {self.average_score}"


class PrestasiLomba(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='prestasi_list')
    judul = models.CharField(max_length=255)
    tingkat = models.CharField(max_length=100, default='Tingkat Kota / Nasional')
    poin = models.IntegerField(default=80)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.judul} ({self.tingkat}) - {self.student.user.full_name}"


class PengalamanOrganisasi(models.Model):
    student = models.ForeignKey(StudentProfile, on_delete=models.CASCADE, related_name='organisasi_list')
    nama_organisasi = models.CharField(max_length=255)
    jabatan = models.CharField(max_length=100, default='Anggota Aktif')
    poin = models.IntegerField(default=70)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.nama_organisasi} ({self.jabatan}) - {self.student.user.full_name}"


class TkaNilai(models.Model):
    """
    Model Nilai Tes Kemampuan Akademik (TKA) SMAN 3 Jakarta.
    Mendukung seluruh mapel TKA relevan sesuai standar model internal:
    1. Matematika
    2. Fisika
    3. Kimia
    4. Biologi
    5. Informatika
    6. Bahasa Inggris
    7. Bahasa Indonesia
    """
    student = models.OneToOneField(StudentProfile, on_delete=models.CASCADE, related_name='tka_score')
    nilai_matematika = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_fisika = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_kimia = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_biologi = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_informatika = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_bahasa_inggris = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    nilai_bahasa_indonesia = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    mapel_pilihan_nama = models.CharField(max_length=100, default='Fisika')
    nilai_mapel_pilihan = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    mapel_pilihan_2_nama = models.CharField(max_length=100, default='Kimia')
    nilai_mapel_pilihan_2 = models.DecimalField(max_digits=5, decimal_places=1, default=0.0)
    bukti_dokumen_url = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    @property
    def average_score(self):
        scores = [
            self.nilai_matematika,
            self.nilai_bahasa_indonesia,
            self.nilai_bahasa_inggris,
            self.nilai_mapel_pilihan,
            self.nilai_mapel_pilihan_2,
        ]
        valid = [float(s) for s in scores if float(s) > 0]
        if not valid:
            return 0.0
        return round(sum(valid) / len(valid), 1)

    def __str__(self):
        return f"TKA {self.student.user.full_name}: Avg {self.average_score}"

