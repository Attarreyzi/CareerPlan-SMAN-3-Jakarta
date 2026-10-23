from django.contrib import admin
from .models import RaporNilai, PrestasiLomba, PengalamanOrganisasi

@admin.register(RaporNilai)
class RaporNilaiAdmin(admin.ModelAdmin):
    list_display = ('student', 'mapel_code', 'semester_1', 'semester_2', 'semester_3', 'semester_4', 'semester_5', 'average_score')
    list_filter = ('mapel_code',)
    search_fields = ('student__user__full_name', 'student__nisn')

@admin.register(PrestasiLomba)
class PrestasiLombaAdmin(admin.ModelAdmin):
    list_display = ('judul', 'student', 'tingkat', 'poin')
    search_fields = ('judul', 'student__user__full_name')

@admin.register(PengalamanOrganisasi)
class PengalamanOrganisasiAdmin(admin.ModelAdmin):
    list_display = ('nama_organisasi', 'student', 'jabatan', 'poin')
    search_fields = ('nama_organisasi', 'student__user__full_name')
