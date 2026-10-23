from django.contrib import admin
from .models import RiasecQuestion, RiasecStudentResult

@admin.register(RiasecQuestion)
class RiasecQuestionAdmin(admin.ModelAdmin):
    list_display = ('nomor', 'riasec_type', 'teks', 'deskripsi_tipe')
    list_filter = ('riasec_type',)
    ordering = ('nomor',)

@admin.register(RiasecStudentResult)
class RiasecStudentResultAdmin(admin.ModelAdmin):
    list_display = ('student', 'primary_code', 'score_r', 'score_i', 'score_a', 'score_s', 'score_e', 'score_c', 'created_at')
    search_fields = ('student__user__full_name', 'primary_code')
