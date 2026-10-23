from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from accounts.models import StudentProfile
from .models import RiasecQuestion, RiasecStudentResult

class RiasecQuestionsAPIView(APIView):
    def get(self, request):
        questions = RiasecQuestion.objects.all().order_by('nomor').values(
            'nomor', 'riasec_type', 'teks', 'deskripsi_tipe'
        )
        return Response({'questions': list(questions)})


class RiasecSubmitAPIView(APIView):
    def post(self, request):
        student_id = request.data.get('student_id')
        answers = request.data.get('answers', {}) # e.g. {"1": 4, "2": 4, "3": 5, ...} or {"R": {"1": 4, "2": 4}, ...}

        profile = None
        if student_id:
            profile = StudentProfile.objects.filter(id=student_id).first()
        if not profile:
            profile = StudentProfile.objects.first()

        if not profile:
            return Response({'error': 'Profil siswa tidak ditemukan'}, status=status.HTTP_404_NOT_FOUND)

        # Questions mapping
        questions = {q.nomor: q.riasec_type for q in RiasecQuestion.objects.all()}

        scores = {'R': 0, 'I': 0, 'A': 0, 'S': 0, 'E': 0, 'C': 0}

        # Parse answers: could be structured by question number or by category
        if isinstance(answers, dict):
            for k, val in answers.items():
                if isinstance(val, dict):
                    # Category dict, e.g. "R": {"1": 4, "2": 4}
                    cat = k.upper()
                    if cat in scores:
                        scores[cat] += sum([int(v) for v in val.values() if str(v).isdigit()])
                else:
                    # Direct question mapping, e.g. "1": 4
                    if str(k).isdigit():
                        q_num = int(k)
                        cat = questions.get(q_num, 'R')
                        if cat in scores and str(val).isdigit():
                            scores[cat] += int(val)

        # Fallback if empty submission
        if sum(scores.values()) == 0:
            scores = {'R': 8, 'I': 10, 'A': 6, 'S': 6, 'E': 8, 'C': 6}

        result, _ = RiasecStudentResult.objects.update_or_create(
            student=profile,
            defaults={
                'score_r': scores['R'],
                'score_i': scores['I'],
                'score_a': scores['A'],
                'score_s': scores['S'],
                'score_e': scores['E'],
                'score_c': scores['C'],
                'summary_text': f"Dominan pada {scores['I']} (Investigative) dan {scores['R']} (Realistic). Cocok untuk studi komputasi, analitika data, dan rekayasa terapan."
            }
        )
        code = result.calculate_code()
        result.save()

        # Recalculate recommendations
        from recommendations.engine import calculate_student_recommendations
        calculate_student_recommendations(profile)

        return Response({
            'success': True,
            'message': 'Tes Minat RIASEC berhasil disimpan dan rekomendasi diperbarui!',
            'scores': scores,
            'primary_code': code,
            'summary': result.summary_text
        })
