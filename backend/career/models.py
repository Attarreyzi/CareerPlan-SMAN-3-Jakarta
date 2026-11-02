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
    rumpun = models.ForeignKey(RumpunMinat, on_delete=models.CASCADE, related_name='prodi_list')
    fakultas = models.CharField(max_length=150)
    kode_riasec_cocok = models.CharField(max_length=20, default='IRC')
    mapel_relevan = models.CharField(max_length=100, default='MTK, TIK')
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
