from django.contrib import admin
from django.urls import path
from django.http import HttpResponse, FileResponse, Http404
from django.views.decorators.cache import never_cache
from django.views.generic import RedirectView
from pathlib import Path

# Import API Views
from accounts.views import (
    StudentForgotPasswordAPIView,
    LoginAPIView,
    AktivasiAkunAPIView,
    UpdateStudentProfileAPIView,
    AdminStudentsAPIView,
    AdminResetPasswordAPIView,
    AdminBKTeachersAPIView,
    AdminImportStudentsExcelAPIView,
    AdminExportStudentsExcelView,
    AdminPrintStudentSlipsView,
    AdminDownloadStudentSlipsPDFView,
)
from academic.views import RaporNilaiAPIView, PortofolioAPIView, ValidateDocumentAPIView, ChatbotKonselorAPIView, TkaNilaiAPIView
from assessment.views import RiasecQuestionsAPIView, RiasecSubmitAPIView, RiasecStudentResultAPIView
from career.views import ProdiListAPIView, BahanReferensiAPIView, QAPilihanAPIView, SyncPDDiktiAPIView
from recommendations.views import Top5RecommendationsAPIView, CareerRoadmapAPIView
from counseling.views import BKStudentListAPIView, BKStudentDetailAPIView, BKSaveNoteAPIView

from django.shortcuts import render

@never_cache
def home_view(request):
    """Serve the modular interactive web app with absolute zero caching"""
    response = render(request, 'index.html')
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate, max-age=0, private'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

def download_laporan_saw(request):
    """Endpoint langsung download dokumen Word Laporan Metodologi SAW"""
    candidate_paths = [
        Path(__file__).resolve().parent.parent / 'static' / 'docs' / 'Laporan_Metodologi_Pembobotan_TKA_Rapor_SAW.docx',
        Path(__file__).resolve().parent.parent / 'Laporan_Metodologi_Pembobotan_TKA_Rapor_SAW.docx',
        Path(__file__).resolve().parent.parent.parent / 'Laporan_Metodologi_Pembobotan_TKA_Rapor_SAW.docx',
    ]
    for p in candidate_paths:
        if p.exists():
            return FileResponse(
                open(p, 'rb'),
                as_attachment=True,
                filename='Laporan_Metodologi_Pembobotan_TKA_Rapor_SAW.docx',
                content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )
    raise Http404('Dokumen Word tidak ditemukan')

def download_workflow_saw(request):
    """Endpoint langsung download dokumen Word Struktur & Workflow Sistem SAW"""
    candidate_paths = [
        Path(__file__).resolve().parent.parent / 'static' / 'docs' / 'Laporan_Struktur_dan_Workflow_Sistem_SAW.docx',
        Path(__file__).resolve().parent.parent / 'Laporan_Struktur_dan_Workflow_Sistem_SAW.docx',
        Path(__file__).resolve().parent.parent.parent / 'Laporan_Struktur_dan_Workflow_Sistem_SAW.docx',
    ]
    for p in candidate_paths:
        if p.exists():
            return FileResponse(
                open(p, 'rb'),
                as_attachment=True,
                filename='Laporan_Struktur_dan_Workflow_Sistem_SAW.docx',
                content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )
    raise Http404('Dokumen Word Struktur & Workflow tidak ditemukan')

def download_laporan_kebutuhan(request):
    """Endpoint download Dokumen Word Laporan Spesifikasi Kebutuhan Fungsional & Non-Fungsional (SRS)"""
    candidate_paths = [
        Path(__file__).resolve().parent.parent.parent / 'LAPORAN_KEBUTUHAN_FUNGSIONAL_DAN_NONFUNGSIONAL_SMAN3.docx',
        Path(__file__).resolve().parent.parent / 'static' / 'docs' / 'LAPORAN_KEBUTUHAN_FUNGSIONAL_DAN_NONFUNGSIONAL_SMAN3.docx',
        Path(__file__).resolve().parent.parent / 'LAPORAN_KEBUTUHAN_FUNGSIONAL_DAN_NONFUNGSIONAL_SMAN3.docx',
    ]
    for p in candidate_paths:
        if p.exists():
            return FileResponse(
                open(p, 'rb'),
                as_attachment=True,
                filename='LAPORAN_KEBUTUHAN_FUNGSIONAL_DAN_NONFUNGSIONAL_SMAN3.docx',
                content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )
    raise Http404('Dokumen Word Kebutuhan Sistem tidak ditemukan')

def download_laporan_lengkap(request):
    """Endpoint download Dokumen Master Lengkap Pembobotan & Rekomendasi Prodi SNBP untuk BK"""
    candidate_paths = [
        Path(__file__).resolve().parent.parent / 'static' / 'docs' / 'LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx',
        Path(__file__).resolve().parent.parent.parent / 'LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx',
        Path(__file__).resolve().parent.parent / 'LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx',
        Path(__file__).resolve().parent.parent / 'static' / 'docs' / 'Laporan_Pembobotan_dan_Rekomendasi_Prodi_Untuk_Guru_BK.docx',
    ]
    for p in candidate_paths:
        if p.exists():
            return FileResponse(
                open(p, 'rb'),
                as_attachment=True,
                filename='LAPORAN_LENGKAP_PEMBOBOTAN_DAN_REKOMENDASI_PRODI_BK_SMAN3.docx',
                content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )
    raise Http404('Dokumen Master Word tidak ditemukan')

urlpatterns = [
    # Download Dokumen Spesifikasi Kebutuhan Sistem (SRS Fungsional & Non-Fungsional)
    path('download-laporan-kebutuhan/', download_laporan_kebutuhan, name='download_laporan_kebutuhan'),
    # Download Dokumen Master Lengkap (BK & Metodologi SNBP)
    path('download-laporan-lengkap/', download_laporan_lengkap, name='download_laporan_lengkap'),
    path('download-laporan-bk/', download_laporan_lengkap, name='download_laporan_bk'),
    # Download Dokumen Word Laporan Metodologi SAW
    path('download-laporan-saw/', download_laporan_saw, name='download_laporan_saw'),
    # Download Dokumen Word Struktur & Workflow Sistem SAW
    path('download-workflow-saw/', download_workflow_saw, name='download_workflow_saw'),
    # Redirect admin bawaan langsung ke portal resmi SMAN 3 (Satu Pintu)
    path('admin/', RedirectView.as_view(url='/', permanent=False), name='admin_redirect'),
    path('django-control-panel/', admin.site.urls),

    # Web App Interface
    path('', home_view, name='home'),

    # 1. Accounts & Auth
    path('api/auth/login/', LoginAPIView.as_view(), name='api_login'),
    path('api/auth/aktivasi/', AktivasiAkunAPIView.as_view(), name='api_aktivasi'),
    path('api/auth/forgot-password/', StudentForgotPasswordAPIView.as_view(), name='api_forgot_password'),
    path('api/auth/profile/', UpdateStudentProfileAPIView.as_view(), name='api_profile'),

    # 2. Academic, Rapor, TKA & Document Validation AI
    path('api/academic/rapor/', RaporNilaiAPIView.as_view(), name='api_rapor'),
    path('api/academic/tka/', TkaNilaiAPIView.as_view(), name='api_tka'),
    path('api/academic/portofolio/', PortofolioAPIView.as_view(), name='api_portofolio'),
    path('api/academic/validate-document/', ValidateDocumentAPIView.as_view(), name='api_validate_document'),
    path('api/academic/chatbot/', ChatbotKonselorAPIView.as_view(), name='api_chatbot'),

    # 3. Assessment (RIASEC)
    path('api/assessment/questions/', RiasecQuestionsAPIView.as_view(), name='api_riasec_questions'),
    path('api/assessment/submit/', RiasecSubmitAPIView.as_view(), name='api_riasec_submit'),
    path('api/assessment/result/', RiasecStudentResultAPIView.as_view(), name='api_riasec_result'),

    # 4. Career Master & Referensi
    path('api/career/prodi/', ProdiListAPIView.as_view(), name='api_prodi'),
    path('api/career/sync-pddikti/', SyncPDDiktiAPIView.as_view(), name='api_sync_pddikti'),
    path('api/career/referensi/', BahanReferensiAPIView.as_view(), name='api_referensi'),
    path('api/career/qa/', QAPilihanAPIView.as_view(), name='api_qa'),

    # 5. Recommendations & Roadmap
    path('api/recommendations/top5/', Top5RecommendationsAPIView.as_view(), name='api_top5'),
    path('api/recommendations/roadmap/', CareerRoadmapAPIView.as_view(), name='api_roadmap'),

    # 6. Counseling (Guru BK)
    path('api/counseling/students/', BKStudentListAPIView.as_view(), name='api_bk_students'),
    path('api/counseling/student/<int:student_id>/detail/', BKStudentDetailAPIView.as_view(), name='api_bk_student_detail'),
    path('api/counseling/notes/save/', BKSaveNoteAPIView.as_view(), name='api_bk_save_note'),

    # 7. Admin Management (Terintegrasi Akun Siswa & BK)
    path('api/admin/students/', AdminStudentsAPIView.as_view(), name='api_admin_students'),
    path('api/admin/students/import-excel/', AdminImportStudentsExcelAPIView.as_view(), name='api_admin_students_import'),
    path('api/admin/students/export-excel/', AdminExportStudentsExcelView.as_view(), name='api_admin_students_export_excel'),
    path('api/admin/students/cetak-slip/', AdminPrintStudentSlipsView.as_view(), name='api_admin_students_cetak_slip'),
    path('api/admin/students/cetak-slip-pdf/', AdminDownloadStudentSlipsPDFView.as_view(), name='api_admin_students_cetak_slip_pdf'),
    path('api/admin/students/reset-password/', AdminResetPasswordAPIView.as_view(), name='api_admin_reset_password'),
    path('api/admin/bk/', AdminBKTeachersAPIView.as_view(), name='api_admin_bk'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
