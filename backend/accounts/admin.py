from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, StudentProfile, TeacherBKProfile

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'full_name', 'role', 'is_staff', 'is_active')
    list_filter = ('role', 'is_staff', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Info Khusus SMAN 3', {'fields': ('role', 'full_name')}),
    )

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'nisn', 'kelas', 'is_activated', 'minat_awal', 'cita_cita')
    search_fields = ('user__username', 'user__full_name', 'nisn', 'kelas')
    list_filter = ('kelas', 'is_activated', 'minat_awal')

@admin.register(TeacherBKProfile)
class TeacherBKProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'nip', 'jabatan')
    search_fields = ('user__username', 'user__full_name', 'nip')
