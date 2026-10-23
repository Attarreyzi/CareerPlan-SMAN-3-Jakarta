from rest_framework.views import APIView
from rest_framework.response import Response
from .models import ProgramStudi, BahanReferensi, QAPilihan, RumpunMinat

class ProdiListAPIView(APIView):
    def get(self, request):
        prodis = ProgramStudi.objects.all().select_related('rumpun')
        data = [{
            'id': p.id,
            'nama': p.nama,
            'rumpun': p.rumpun.nama,
            'fakultas': p.fakultas,
            'kode_riasec': p.kode_riasec_cocok,
            'mapel_relevan': p.mapel_relevan,
            'deskripsi': p.deskripsi,
            'daya_tampung': p.daya_tampung,
            'tingkat_keketatan': p.tingkat_keketatan
        } for p in prodis]
        return Response({'prodi': data})


class BahanReferensiAPIView(APIView):
    def get(self, request):
        refs = BahanReferensi.objects.filter(is_verified_by_bk=True).order_by('-created_at')
        data = [{
            'id': r.id,
            'judul': r.judul,
            'kategori': r.kategori,
            'ringkasan': r.ringkasan,
            'tautan_resmi': r.tautan_resmi
        } for r in refs]
        return Response({'referensi': data})


class QAPilihanAPIView(APIView):
    def get(self, request):
        qas = QAPilihan.objects.all().order_by('nomor')
        data = [{
            'nomor': q.nomor,
            'pertanyaan': q.pertanyaan,
            'jawaban': q.jawaban,
            'sumber_resmi': q.sumber_resmi
        } for q in qas]
        return Response({'qa_list': data})
