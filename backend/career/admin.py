from django.contrib import admin
from .models import RumpunMinat, ProgramStudi, BahanReferensi, QAPilihan

@admin.register(RumpunMinat)
class RumpunMinatAdmin(admin.ModelAdmin):
    list_display = ('nama', 'mapel_utama')

@admin.register(ProgramStudi)
class ProgramStudiAdmin(admin.ModelAdmin):
    list_display = ('nama', 'rumpun', 'fakultas', 'kode_riasec_cocok', 'mapel_relevan', 'daya_tampung', 'tingkat_keketatan')
    list_filter = ('rumpun', 'fakultas')
    search_fields = ('nama', 'fakultas')

@admin.register(BahanReferensi)
class BahanReferensiAdmin(admin.ModelAdmin):
    list_display = ('judul', 'kategori', 'tautan_resmi', 'is_verified_by_bk')
    list_filter = ('kategori', 'is_verified_by_bk')

@admin.register(QAPilihan)
class QAPilihanAdmin(admin.ModelAdmin):
    list_display = ('nomor', 'pertanyaan', 'sumber_resmi')
    ordering = ('nomor',)
