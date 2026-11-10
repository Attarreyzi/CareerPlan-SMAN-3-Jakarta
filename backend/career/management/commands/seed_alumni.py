from django.core.management.base import BaseCommand
from career.models import PerguruanTinggi, HistoriAlumniLolos, ProgramStudi, ProdiKampusQuota

class Command(BaseCommand):
    help = 'Seed data riil kelolosan alumni SMAN 3 Jakarta (SNBP, SNBT, PPKB, Mandiri, IUP)'

    def handle(self, *args, **options):
        # 1. Master Kampus
        kampus_list = [
            {"nama": "Universitas Indonesia", "singkatan": "UI", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "Universitas Negeri Jakarta", "singkatan": "UNJ", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "Universitas Pembangunan Nasional Veteran Jakarta", "singkatan": "UPNVJ", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "Politeknik Negeri Jakarta", "singkatan": "PNJ", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "UIN Syarif Hidayatullah Jakarta", "singkatan": "UIN Jakarta", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "Politeknik Media Kreatif", "singkatan": "Polimedia", "provinsi": "DKI Jakarta", "is_dki_jakarta": True},
            {"nama": "Institut Teknologi Bandung", "singkatan": "ITB", "provinsi": "Jawa Barat", "is_dki_jakarta": False},
            {"nama": "Institut Pertanian Bogor", "singkatan": "IPB", "provinsi": "Jawa Barat", "is_dki_jakarta": False},
            {"nama": "Universitas Padjadjaran", "singkatan": "UNPAD", "provinsi": "Jawa Barat", "is_dki_jakarta": False},
            {"nama": "Universitas Pendidikan Indonesia", "singkatan": "UPI", "provinsi": "Jawa Barat", "is_dki_jakarta": False},
            {"nama": "Universitas Gadjah Mada", "singkatan": "UGM", "provinsi": "D.I. Yogyakarta", "is_dki_jakarta": False},
            {"nama": "ISI Yogyakarta", "singkatan": "ISI YK", "provinsi": "D.I. Yogyakarta", "is_dki_jakarta": False},
            {"nama": "Institut Teknologi Sepuluh Nopember", "singkatan": "ITS", "provinsi": "Jawa Timur", "is_dki_jakarta": False},
            {"nama": "Universitas Brawijaya", "singkatan": "UB", "provinsi": "Jawa Timur", "is_dki_jakarta": False},
            {"nama": "Universitas Airlangga", "singkatan": "UNAIR", "provinsi": "Jawa Timur", "is_dki_jakarta": False},
            {"nama": "Universitas Diponegoro", "singkatan": "UNDIP", "provinsi": "Jawa Tengah", "is_dki_jakarta": False},
            {"nama": "Universitas Sebelas Maret", "singkatan": "UNS", "provinsi": "Jawa Tengah", "is_dki_jakarta": False},
            {"nama": "Universitas Udayana", "singkatan": "UNUD", "provinsi": "Bali", "is_dki_jakarta": False},
            {"nama": "Universitas Negeri Surabaya", "singkatan": "UNESA", "provinsi": "Jawa Timur", "is_dki_jakarta": False},
        ]

        for k in kampus_list:
            PerguruanTinggi.objects.update_or_create(
                nama=k["nama"],
                defaults={
                    "singkatan": k["singkatan"],
                    "provinsi": k["provinsi"],
                    "is_dki_jakarta": k["is_dki_jakarta"]
                }
            )

        # 2. Data Riil Alumni Lolos SNBP (18 Siswa SMAN 3 Jakarta)
        snbp_alumni = [
            ("Darrel Rifathir Arwa", "XII A", "SNBP", "Ilmu Komputer", "Universitas Indonesia"),
            ("Salsabila Mazaya", "XII A", "SNBP", "Sastra Rusia", "Universitas Indonesia"),
            ("Az-Zahra Keyla Sabrina", "XII A", "SNBP", "Sosiologi", "Universitas Negeri Jakarta"),
            ("Muhammad Zikri Fadillah Said", "XII B", "SNBP", "Bisnis kreatif", "Universitas Indonesia"),
            ("Yehezkiel Bona Gogo Manik", "XII B", "SNBP", "Ilmu Komunikasi", "Universitas Pembangunan Nasional Veteran Jakarta"),
            ("Athisa Putri Widyaningtyas", "XII C", "SNBP", "Arsitektur Lansekap", "Institut Pertanian Bogor"),
            ("Meycilla Nabila Zahra", "XII C", "SNBP", "Hubungan Masyarakat (D3)", "Universitas Indonesia"),
            ("Abid Pasya Ariyadi", "XII C", "SNBP", "Geografi", "Universitas Indonesia"),
            ("Daneyla Dwi Larassati", "XII C", "SNBP", "Manajemen Bisnis Pariwisata (D4)", "Universitas Indonesia"),
            ("Luna Diandra Tanusaputra", "XII D", "SNBP", "Produksi Media", "Universitas Indonesia"),
            ("Muhammad Arvin Raditya", "XII E", "SNBP", "Ekonomi Syariah", "Institut Pertanian Bogor"),
            ("Anindita Maheswari Jaya", "XII E", "SNBP", "Hukum", "Universitas Indonesia"),
            ("Nayla Andrea Maharani", "XII E", "SNBP", "Psikologi", "Universitas Pendidikan Indonesia"),
            ("Muhammad Faqih", "XII G", "SNBP", "Teknik Pertambangan dan Perminyakan (FTTM)", "Institut Teknologi Bandung"),
            ("Nadhira Maysura", "XII G", "SNBP", "Pendidikan Bahasa Arab", "Universitas Negeri Jakarta"),
            ("Junior Ariel", "XII H", "SNBP", "Manajemen Sumberdaya Lahan", "Institut Pertanian Bogor"),
            ("Anandito Gilardino", "XII H", "SNBP", "Filsafat", "Universitas Gadjah Mada"),
            ("Mareeq Prayata Setiawan", "XII I", "SNBP", "Elektronika dan Instrumentasi (S1)", "Universitas Gadjah Mada"),
        ]

        # 3. Data Riil Alumni Lolos PPKB UI (9 Siswa)
        ppkb_alumni = [
            ("Syarifa Zuleika Zivana Al-Haddad", "XII B", "PPKB", "Sastra Indonesia", "Universitas Indonesia"),
            ("Azka Dwi Khaerani", "XII D", "PPKB", "Administrasi Asuransi dan Aktuaria (D3)", "Universitas Indonesia"),
            ("Nauli Zazkia Zahra", "XII E", "PPKB", "Penyiaran Multimedia (D3)", "Universitas Indonesia"),
            ("Bianca Aisyah Narendrani", "XII F", "PPKB", "Hubungan Masyarakat (D3)", "Universitas Indonesia"),
            ("Syaulia Zahra", "XII G", "PPKB", "Sastra Belanda", "Universitas Indonesia"),
            ("Najwa Zella Fathiyya", "XII H", "PPKB", "Administrasi Perpajakan (D3)", "Universitas Indonesia"),
            ("Rezila Desfiani", "XII I", "PPKB", "Sastra Jawa", "Universitas Indonesia"),
            ("Ginaci", "XII I", "PPKB", "Geografi", "Universitas Indonesia"),
            ("Ainayya Alifia", "XII G", "PPKB", "Arkeologi", "Universitas Indonesia"),
        ]

        # 4. Data Riil Alumni Lolos IUP & Talent Scouting
        talent_iup = [
            ("Marvelino Saladin Irawan", "XII C", "TALENT_SCOUTING", "Teknik Mesin", "Universitas Indonesia"),
            ("Aathirra Noortyanisa Noersamjah", "XII G", "TALENT_SCOUTING", "Manajemen (Single Degree)", "Universitas Indonesia"),
            ("Devina Ayu L", "XII D", "TALENT_SCOUTING", "Manajemen", "Universitas Indonesia"),
            ("Aathirra Noortyanisa Noersamjah", "XII G", "IUP", "Manajemen", "Universitas Gadjah Mada"),
            ("Aqiila Sabina Arindi", "XII C", "IUP", "Ilmu Komunikasi", "Universitas Padjadjaran"),
        ]

        # 5. Sampel Unggulan SNBT & Mandiri
        snbt_mandiri = [
            ("Rizki Setio Ramadhan", "XII A", "SNBT", "Teknologi Pangan", "Institut Pertanian Bogor"),
            ("Fathi Fawwaz Amanullah", "XII A", "SNBT", "Ilmu Komputer", "Universitas Negeri Jakarta"),
            ("Jessenia Naveda Alesha Widodo", "XII E", "SNBT", "Sekolah Bisnis dan Manajemen (SBM)", "Institut Teknologi Bandung"),
            ("Raphael Bonatua Halomoan Situmorang", "XII B", "SNBT", "Perencanaan Wilayah dan Kota", "Institut Teknologi Sepuluh Nopember"),
            ("Hazel Zahran Rianto", "XII F", "SNBT", "Biologi", "Universitas Airlangga"),
            ("Alexander Bintang Perdana Rahardian", "XII F", "SNBT", "Teknik Mesin", "Universitas Brawijaya"),
            ("Florenza Priyo Haaniyah", "XII A", "MANDIRI", "Perencanaan Wilayah dan Kota (SAPPK)", "Institut Teknologi Bandung"),
            ("Muhammad Rizky Akram", "XII F", "MANDIRI", "Kedokteran", "Universitas Brawijaya"),
            ("Azalia Talita Carissya", "XII G", "MANDIRI", "Ilmu Hukum", "Universitas Indonesia"),
            ("Mathhew Osaze", "XII B", "MANDIRI", "Teknik Elektro", "Universitas Brawijaya"),
        ]

        all_alumni = snbp_alumni + ppkb_alumni + talent_iup + snbt_mandiri

        HistoriAlumniLolos.objects.all().delete()
        count = 0
        for nama, kelas, jalur, prodi, kampus in all_alumni:
            HistoriAlumniLolos.objects.create(
                nama_alumni=nama,
                kelas_alumni=kelas,
                jalur=jalur,
                nama_prodi=prodi,
                nama_kampus=kampus,
                tahun_lolos=2025
            )
            count += 1

        self.stdout.write(self.style.SUCCESS(f"Berhasil mengimpor {count} data alumni riil SMAN 3 Jakarta."))

