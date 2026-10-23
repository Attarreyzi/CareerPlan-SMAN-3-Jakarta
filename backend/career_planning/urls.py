"""
URL configuration for career_planning project - SMAN 3 Jakarta.
"""

from django.contrib import admin
from django.urls import path
from django.shortcuts import render

# Import API Views
from accounts.views import LoginAPIView, AktivasiAkunAPIView, UpdateStudentProfileAPIView
from academic.views import RaporNilaiAPIView, PortofolioAPIView
from assessment.views import RiasecQuestionsAPIView, RiasecSubmitAPIView
from career.views import ProdiListAPIView, BahanReferensiAPIView, QAPilihanAPIView
from recommendations.views import Top5RecommendationsAPIView, CareerRoadmapAPIView
from counseling.views import BKStudentListAPIView, BKStudentDetailAPIView, BKSaveNoteAPIView

def home_view(request):
    """Serve the interactive web app at root URL"""
    return render(request, 'index.html')

urlpatterns = [
    # Django Admin Site
    path('admin/', admin.site.urls),

    # Web App Interface
    path('', home_view, name='home'),

    # 1. Accounts & Auth
    path('api/auth/login/', LoginAPIView.as_view(), name='api_login'),
    path('api/auth/aktivasi/', AktivasiAkunAPIView.as_view(), name='api_aktivasi'),
    path('api/auth/profile/', UpdateStudentProfileAPIView.as_view(), name='api_profile'),

    # 2. Academic & Rapor
    path('api/academic/rapor/', RaporNilaiAPIView.as_view(), name='api_rapor'),
    path('api/academic/portofolio/', PortofolioAPIView.as_view(), name='api_portofolio'),

    # 3. Assessment (RIASEC)
    path('api/assessment/questions/', RiasecQuestionsAPIView.as_view(), name='api_riasec_questions'),
    path('api/assessment/submit/', RiasecSubmitAPIView.as_view(), name='api_riasec_submit'),

    # 4. Career Master & Referensi
    path('api/career/prodi/', ProdiListAPIView.as_view(), name='api_prodi'),
    path('api/career/referensi/', BahanReferensiAPIView.as_view(), name='api_referensi'),
    path('api/career/qa/', QAPilihanAPIView.as_view(), name='api_qa'),

    # 5. Recommendations & Roadmap
    path('api/recommendations/top5/', Top5RecommendationsAPIView.as_view(), name='api_top5'),
    path('api/recommendations/roadmap/', CareerRoadmapAPIView.as_view(), name='api_roadmap'),

    # 6. Counseling (Guru BK)
    path('api/counseling/students/', BKStudentListAPIView.as_view(), name='api_bk_students'),
    path('api/counseling/student/<int:student_id>/detail/', BKStudentDetailAPIView.as_view(), name='api_bk_student_detail'),
    path('api/counseling/notes/save/', BKSaveNoteAPIView.as_view(), name='api_bk_save_note'),
]

from django.conf import settings
from django.conf.urls.static import static

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])

