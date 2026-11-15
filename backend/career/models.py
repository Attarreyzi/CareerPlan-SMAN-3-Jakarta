from django.db import models

class RumpunMinat(models.Model):
    nama = models.CharField(max_length=100, unique=True)
    deskripsi = models.TextField(blank=True)
    mapel_utama = models.CharField(max_length=100, default='MTK, TIK, FIS', help_text="Kode mapel utama SNBP")

    def __str__(self):
        return self.nama


class ProgramStudi(models.Model):
    nomor_urut = models.IntegerField(default=1)
    nama = models.CharField(max_length=150, unique=True)
    bidang = models.CharField(max_length=150, default='Umum')
    rumpun = models.ForeignKey(RumpunMinat, on_delete=models.CASCADE, related_name='prodi_list')
    fakultas = models.CharField(max_length=150)
    kode_riasec_cocok = models.CharField(max_length=20, default='IRC')
    mapel_relevan = models.CharField(max_length=100, default='MTK, TIK')
    mapel_tka_relevan = models.CharField(max_length=150, default='Matematika')
    mapel_rapor_relevan = models.CharField(max_length=150, default='Matematika')
    bobot_matematika = models.FloatField(default=0.0)
    bobot_fisika = models.FloatField(default=0.0)
    bobot_kimia = models.FloatField(default=0.0)
    bobot_biologi = models.FloatField(default=0.0)
    bobot_informatika = models.FloatField(default=0.0)
    bobot_inggris = models.FloatField(default=0.0)
    bobot_indonesia = models.FloatField(default=0.0)
    mapel_pendukung_resmi = models.CharField(max_length=255, blank=True)
    deskripsi = models.TextField(blank=True)
    peluang_karier = models.TextField(help_text="Daftar profesi dipisah koma")
    career_gap = models.TextField(help_text="Keterampilan atau gap persiapan studi")
    sumber_resmi_nama = models.CharField(max_length=150, default='SNPMB Kemdikbud RI')
    sumber_resmi_url = models.URLField(default='https://snpmb.bppp.kemdikbud.go.id')
    daya_tampung = models.IntegerField(default=60)
    tingkat_keketatan = models.CharField(max_length=50, default='Sangat Ketat (1:25)')

    class Meta:
        verbose_name_plural = "Program Studi"

    def __str__(self):
        return f"{self.nama} ({self.fakultas})"


class PerguruanTinggi(models.Model):
    nama = models.CharField(max_length=150, unique=True)
    singkatan = models.CharField(max_length=30)
    provinsi = models.CharField(max_length=100, default='DKI Jakarta')
    is_dki_jakarta = models.BooleanField(default=False)
    akreditasi = models.CharField(max_length=20, default='Unggul')
    logo_url = models.CharField(max_length=255, blank=True, null=True)

    class Meta:
        verbose_name_plural = "Perguruan Tinggi"
        ordering = ['nama']

    def __str__(self):
        return f"{self.nama} ({self.singkatan})"


class HistoriAlumniLolos(models.Model):
    JALUR_CHOICES = (
        ('SNBP', 'SNBP (Prestasi Rapor)'),
        ('SNBT', 'SNBT (UTBK)'),
        ('PPKB', 'PPKB UI (Rapor Mandiri)'),
        ('MANDIRI', 'Ujian Mandiri PTN'),
        ('TALENT_SCOUTING', 'Talent Scouting UI'),
        ('IUP', 'International Undergraduate Program'),
        ('SPANPTKIN', 'SPAN-PTKIN Keagamaan'),
        ('POLITEKNIK', 'Politeknik Negeri / Kedinasan'),
        ('PTLN', 'Perguruan Tinggi Luar Negeri'),
        ('PTS', 'Perguruan Tinggi Swasta'),
    )

    nama_alumni = models.CharField(max_length=150)
    kelas_alumni = models.CharField(max_length=20)
    jalur = models.CharField(max_length=30, choices=JALUR_CHOICES, default='SNBP')
    nama_prodi = models.CharField(max_length=150)
    nama_kampus = models.CharField(max_length=150)
    tahun_lolos = models.IntegerField(default=2025)
    keterangan = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "Histori Alumni Lolos PTN"
        ordering = ['-tahun_lolos', 'jalur', 'nama_alumni']

    def __str__(self):
        return f"{self.nama_alumni} ({self.kelas_alumni}) - {self.nama_prodi} [{self.nama_kampus}] ({self.jalur})"


class ProdiKampusQuota(models.Model):
    prodi = models.ForeignKey(ProgramStudi, on_delete=models.CASCADE, related_name='kampus_quotas')
    ptn = models.ForeignKey(PerguruanTinggi, on_delete=models.CASCADE, related_name='prodi_quotas')
    daya_tampung_snbp = models.IntegerField(default=50)
    keketatan_snbp = models.CharField(max_length=50, default='1:15')
    total_alumni_snbp = models.IntegerField(default=0)
    total_alumni_snbt = models.IntegerField(default=0)
    total_alumni_mandiri = models.IntegerField(default=0)
    indeks_sekolah = models.CharField(max_length=50, default='Sangat Kuat (Jejak Historis Aktif)')

    class Meta:
        unique_together = ('prodi', 'ptn')
        verbose_name_plural = "Kuota & Indeks Alumni Prodi per Kampus"

    def __str__(self):
        return f"{self.prodi.nama} - {self.ptn.singkatan}: SNBP {self.total_alumni_snbp} Alumni"


class BahanReferensi(models.Model):
    judul = models.CharField(max_length=255)
    kategori = models.CharField(max_length=100, default='Jurusan & Karier')
    ringkasan = models.TextField()
    tautan_resmi = models.URLField()
    is_verified_by_bk = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.judul} [{self.kategori}]"


class QAPilihan(models.Model):
    nomor = models.IntegerField(default=1)
    pertanyaan = models.CharField(max_length=255)
    jawaban = models.TextField()
    sumber_resmi = models.CharField(max_length=200, default='Panduan Kurikulum & SNPMB BPPP Kemdikbud')

    class Meta:
        ordering = ['nomor']

    def __str__(self):
        return f"Q{self.nomor}: {self.pertanyaan[:50]}..."
