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
    LogoutAPIView,
    AktivasiAkunAPIView,
    UpdateStudentProfileAPIView,
    AdminStudentsAPIView,
    AdminResetPasswordAPIView,
    AdminBKTeachersAPIView,
    AdminImportStudentsExcelAPIView,
    AdminExportStudentsExcelView,
    AdminPrintStudentSlipsView,
    AdminDownloadStudentSlipsPDFView,
    AdminReferensiInspectAPIView,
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

def download_srs_filled(request):
    """Endpoint download Dokumen SRS Template yang Sudah Diisi Lengkap"""
    candidate_paths = [
        Path(__file__).resolve().parent.parent.parent / '02_SRS_Career_Planning_FILLED.docx',
        Path(__file__).resolve().parent.parent / '02_SRS_Career_Planning_FILLED.docx',
    ]
    for p in candidate_paths:
        if p.exists():
            return FileResponse(
                open(p, 'rb'),
                as_attachment=True,
                filename='02_SRS_Career_Planning_FILLED.docx',
                content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
            )
    raise Http404('Dokumen 02_SRS_Career_Planning_FILLED.docx tidak ditemukan')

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
    """Endpoint download ringkasan Daftar Siswa Kelas XII untuk Guru BK (.pdf) tanpa NISN."""
    if not (request.user.is_authenticated and getattr(request.user, 'role', None) in ('bk', 'admin')):
        return HttpResponse('Akses ditolak. Hanya untuk Guru BK atau Administrator.', status=403)

    import io
    from reportlab.lib.pagesizes import A4
    from reportlab.lib import colors
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import cm
    from accounts.models import StudentProfile
    from academic.models import RaporNilai
    from recommendations.models import StudentRecommendation

    buf = io.BytesIO()
    doc = SimpleDocTemplate(
        buf,
        pagesize=A4,
        leftMargin=1.0 * cm,
        rightMargin=1.0 * cm,
        topMargin=1.2 * cm,
        bottomMargin=1.2 * cm
    )

    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('BkPdfTitle', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=13, textColor=colors.HexColor('#152C6B'), leading=16, alignment=1)
    sub_style = ParagraphStyle('BkPdfSub', parent=styles['Normal'], fontName='Helvetica', fontSize=9, textColor=colors.HexColor('#475569'), leading=12, alignment=1, spaceAfter=10)
    th_style = ParagraphStyle('BkPdfTh', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.white, leading=11)
    td_style = ParagraphStyle('BkPdfTd', parent=styles['Normal'], fontName='Helvetica', fontSize=8.5, textColor=colors.HexColor('#0F172A'), leading=11)
    td_bold = ParagraphStyle('BkPdfTdBold', parent=styles['Normal'], fontName='Helvetica-Bold', fontSize=8.5, textColor=colors.HexColor('#152C6B'), leading=11)

    elements = [
        Paragraph("SMA NEGERI 3 JAKARTA (TELADAN)", title_style),
        Paragraph("DAFTAR SISWA KELAS XII &amp; REKAPITULASI BIMBINGAN KONSELING", sub_style),
    ]

    table_data = [[
        Paragraph("No", th_style),
        Paragraph("Nama Siswa", th_style),
        Paragraph("Kelas", th_style),
        Paragraph("Rata-Rata Rapor", th_style),
        Paragraph("Rekomendasi Utama", th_style),
        Paragraph("Status Progres", th_style),
    ]]

    students = StudentProfile.objects.select_related('user').all().order_by('kelas', 'user__full_name')
    for idx, s in enumerate(students, start=1):
        rapor_qs = RaporNilai.objects.filter(student=s)
        if rapor_qs.exists():
            avgs = [r.average_score for r in rapor_qs if r.average_score > 0]
            rata_rapor = f"{sum(avgs)/len(avgs):.2f}" if avgs else "-"
        else:
            rata_rapor = "-"
        top_rec = StudentRecommendation.objects.filter(student=s).order_by('rank').first()
        rekom = f"{top_rec.prodi.nama} ({top_rec.match_percentage}%)" if top_rec and top_rec.prodi else (s.cita_cita or '-')
        status_prog = 'Aktif' if s.is_activated else 'Belum Aktivasi'

        table_data.append([
            Paragraph(str(idx), td_style),
            Paragraph(s.user.full_name or s.user.username, td_bold),
            Paragraph(s.kelas or '-', td_style),
            Paragraph(rata_rapor, td_style),
            Paragraph(rekom, td_style),
            Paragraph(status_prog, td_style),
        ])

    bk_table = Table(
        table_data,
        colWidths=[1.0 * cm, 4.6 * cm, 2.3 * cm, 2.5 * cm, 5.6 * cm, 3.0 * cm],
        repeatRows=1
    )
    bk_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#152C6B')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor('#F8FAFC')]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ALIGN', (0, 0), (0, -1), 'CENTER'),
        ('ALIGN', (3, 0), (3, -1), 'CENTER'),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    elements.append(bk_table)
    doc.build(elements)

    buf.seek(0)
    response = HttpResponse(buf.getvalue(), content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="Daftar_Siswa_Kelas_XII_BK_SMAN3.pdf"'
    return response

urlpatterns = [
    # Download Dokumen Spesifikasi Kebutuhan Sistem (SRS Fungsional & Non-Fungsional)
    path('download-srs-filled/', download_srs_filled, name='download_srs_filled'),
    path('download-srs/', download_srs_filled, name='download_srs'),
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
    path('api/auth/logout/', LogoutAPIView.as_view(), name='api_logout'),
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
    path('api/admin/referensi/inspect/', AdminReferensiInspectAPIView.as_view(), name='api_admin_referensi_inspect'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])
