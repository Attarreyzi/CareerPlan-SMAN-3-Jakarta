from django.contrib import admin
from .models import StudentRecommendation, CareerRoadmap

@admin.register(StudentRecommendation)
class StudentRecommendationAdmin(admin.ModelAdmin):
    list_display = ('student', 'rank', 'prodi', 'match_percentage')
    list_filter = ('rank',)
    search_fields = ('student__user__full_name', 'prodi__nama')

@admin.register(CareerRoadmap)
class CareerRoadmapAdmin(admin.ModelAdmin):
    list_display = ('student', 'target_prodi', 'is_edited_by_student', 'status_review_bk', 'updated_at')
    search_fields = ('student__user__full_name', 'target_prodi')
