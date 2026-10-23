import os
import sys
import django

sys.stdout.reconfigure(encoding='utf-8')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'career_planning.settings')
django.setup()

from django.test import Client

def run_tests():
    c = Client()
    print("🧪 Menjalankan Pengujian API & Template Career Planning SMAN 3...")

    # Test 1: Home View
    r = c.get('/')
    assert r.status_code == 200, f"Home page failed: {r.status_code}"
    print("✅ 1. Home View (index.html) -> Status 200 OK")

    # Test 2: Login Siswa
    r = c.post('/api/auth/login/', {'username': 'raditya pratama', 'password': 'password123', 'role': 'siswa'}, content_type='application/json')
    assert r.status_code == 200, f"Login Siswa failed: {r.json()}"
    siswa_id = r.json()['user']['student_id']
    print(f"✅ 2. Login Siswa -> Status 200 OK (Student ID: {siswa_id})")

    # Test 3: Login Guru BK
    r = c.post('/api/auth/login/', {'username': '197805122003122001', 'password': 'bk123456', 'role': 'bk'}, content_type='application/json')
    assert r.status_code == 200, f"Login BK failed: {r.json()}"
    print("✅ 3. Login Guru BK -> Status 200 OK")

    # Test 4: Rapor Nilai
    r = c.get(f'/api/academic/rapor/?student_id={siswa_id}')
    assert r.status_code == 200, f"Rapor failed: {r.json()}"
    rapor_count = len(r.json()['rapor'])
    print(f"✅ 4. GET Nilai Rapor -> Status 200 OK ({rapor_count} Mata Pelajaran)")

    # Test 5: Submit RIASEC
    sample_answers = {"1": 4, "2": 4, "3": 5, "4": 5, "5": 3, "6": 3, "7": 3, "8": 3, "9": 4, "10": 4, "11": 3, "12": 3}
    r = c.post('/api/assessment/submit/', {'student_id': siswa_id, 'answers': sample_answers}, content_type='application/json')
    assert r.status_code == 200, f"RIASEC Submit failed: {r.json()}"
    code = r.json()['primary_code']
    print(f"✅ 5. POST Submit Tes Minat RIASEC -> Status 200 OK (Holland Code: {code})")

    # Test 6: 5 Rekomendasi Prodi
    r = c.get(f'/api/recommendations/top5/?student_id={siswa_id}')
    assert r.status_code == 200, f"Top 5 Recs failed: {r.json()}"
    top5_count = len(r.json()['recommendations'])
    top_name = r.json()['recommendations'][0]['prodi_name']
    top_pct = r.json()['recommendations'][0]['match_percentage']
    print(f"✅ 6. GET 5 Rekomendasi Prodi -> Status 200 OK ({top5_count} Prodi, #1: {top_name} - {top_pct}%)")

    # Test 7: Career Roadmap
    r = c.get(f'/api/recommendations/roadmap/?student_id={siswa_id}')
    assert r.status_code == 200, f"Roadmap failed: {r.json()}"
    print("✅ 7. GET Career Roadmap 4 Tahun -> Status 200 OK")

    # Test 8: Guru BK Student List & Search
    r = c.get('/api/counseling/students/?search=Raditya')
    assert r.status_code == 200, f"BK Students failed: {r.json()}"
    found_count = r.json()['total_students']
    print(f"✅ 8. GET Guru BK Monitoring Siswa -> Status 200 OK ({found_count} Siswa ditemukan)")

    # Test 9: Aktivasi Akun Siswa Baru (Amanda Putri)
    r = c.post('/api/auth/aktivasi/', {
        'nama': 'Amanda Putri Lestari',
        'kelas': 'XII MIPA 2',
        'default_password': 'teladan3jaya',
        'new_password': 'mypasswordbaru123'
    }, content_type='application/json')
    assert r.status_code == 200, f"Aktivasi failed: {r.json()}"
    print("✅ 9. POST Aktivasi Akun Siswa Baru -> Status 200 OK")

    print("\n🎉 SELURUH PENGUJIAN API BERHASIL 100%! Sistem Backend Django Berfungsi Sempurna.")

if __name__ == '__main__':
    run_tests()
