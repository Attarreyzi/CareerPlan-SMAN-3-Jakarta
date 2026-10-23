from django.contrib import admin
from .models import CatatanKonseling

@admin.register(CatatanKonseling)
class CatatanKonselingAdmin(admin.ModelAdmin):
    list_display = ('student', 'guru_bk', 'rekomendasi_jalur', 'status_validasi', 'created_at')
    search_fields = ('student__user__full_name', 'guru_bk__full_name', 'catatan')
