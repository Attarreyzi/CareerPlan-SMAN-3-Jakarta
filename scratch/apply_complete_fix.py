import re
from bs4 import BeautifulSoup

def transform_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Remove Splash Screen block
    splash_start = '  <!-- SPLASH SCREEN OVERLAY -->'
    splash_end = '  <!-- TOP NAVIGATION BAR -->'
    if splash_start in content and splash_end in content:
        s_idx = content.find(splash_start)
        e_idx = content.find(splash_end, s_idx)
        content = content[:s_idx] + content[e_idx:]

    # 2. Update Header
    old_header = '<header class="bg-teladan-navy text-white sticky top-0 z-40 shadow-md border-b-2 border-teladan-sky/40">'
    new_header = '<header id="mainAppHeader" class="hidden bg-teladan-navy text-white sticky top-0 z-40 shadow-md border-b-2 border-teladan-sky/40">'
    content = content.replace(old_header, new_header)

    # 3. Update topStudentProfileBtn
    old_btn = '<button id="topStudentProfileBtn" onclick="jumpToSiswaStep(0)" class="hidden sm:flex items-center space-x-2 px-3 py-1.5 rounded-xl bg-white/15 hover:bg-white/25 border border-white/20 text-xs font-bold text-white transition hover:scale-105" title="Buka Halaman Akun & Profil Siswa">'
    new_btn = '<button id="topStudentProfileBtn" onclick="jumpToSiswaStep(0)" class="hidden items-center space-x-2 px-3 py-1.5 rounded-xl bg-white/15 hover:bg-white/25 border border-white/20 text-xs font-bold text-white transition hover:scale-105" title="Buka Halaman Akun & Profil Siswa">'
    content = content.replace(old_btn, new_btn)

    # 4. Update view-login container centering
    old_view_login = '<section id="view-login" class="animate-slide-up w-full max-w-6xl mx-auto my-4 sm:my-8">'
    new_view_login = '<section id="view-login" class="animate-slide-up w-full max-w-6xl mx-auto min-h-[calc(100vh-6rem)] flex items-center justify-center py-4 sm:py-8">'
    content = content.replace(old_view_login, new_view_login)

    # 5. Roadmap Edit Area enhancement
    old_rm_edit_area = """            <!-- Edit Roadmap Form Modal / Input (Toggled) -->
            <div id="roadmapEditArea" class="hidden space-y-3 p-4 bg-slate-50 rounded-xl border border-slate-200">
              <label class="block text-xs font-bold text-slate-700">Siswa Mengedit Draf Career Roadmap:</label>
              <div class="space-y-2">
                <input type="text" id="editRm1" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 font-medium" placeholder="Tahun 1">
                <input type="text" id="editRm2" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 font-medium" placeholder="Tahun 2">
                <input type="text" id="editRm3" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 font-medium" placeholder="Tahun 3">
                <input type="text" id="editRm4" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 font-medium" placeholder="Tahun 4">
              </div>
              <div class="flex items-center space-x-2 pt-1">
                <button onclick="saveRoadmapEdit()" class="px-4 py-2 rounded-xl bg-teladan-navy text-white font-bold text-xs">Simpan Perubahan Draf</button>
                <button onclick="toggleRoadmapEdit(false)" class="px-4 py-2 rounded-xl border border-slate-300 text-slate-700 font-bold text-xs">Batal</button>
              </div>
            </div>"""

    new_rm_edit_area = """            <!-- Edit Roadmap Form Modal / Input (Toggled) -->
            <div id="roadmapEditArea" class="hidden space-y-3.5 p-4 bg-slate-50 rounded-xl border border-slate-200">
              <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-200 pb-2.5">
                <div>
                  <label class="block text-xs font-bold text-slate-800">Penyusunan Rencana Aksi Perkuliahan (Tahun 1 s.d. 4):</label>
                  <p class="text-[11px] text-slate-500">Gunakan draf rekomendasi sistem sebagai acuan, atau susun target sendiri sesuai visi karier Anda.</p>
                </div>
                <div class="flex items-center space-x-2 shrink-0">
                  <button type="button" onclick="applySystemRoadmapRecommendation()" class="px-3 py-1.5 rounded-lg bg-blue-50 hover:bg-blue-100 text-teladan-navy border border-blue-200 text-xs font-bold transition flex items-center space-x-1" title="Gunakan template target rekomendasi sistem">
                    <i class="fa-solid fa-wand-magic-sparkles text-xs"></i>
                    <span>Template Sistem</span>
                  </button>
                  <button type="button" onclick="clearRoadmapForm()" class="px-3 py-1.5 rounded-lg bg-rose-50 hover:bg-rose-100 text-rose-700 border border-rose-200 text-xs font-bold transition flex items-center space-x-1" title="Kosongkan formulir untuk menulis sendiri dari awal">
                    <i class="fa-solid fa-eraser text-xs"></i>
                    <span>Tulis Mandiri (Kosongkan)</span>
                  </button>
                </div>
              </div>

              <div class="space-y-2.5">
                <div>
                  <span class="text-[11px] font-bold text-teladan-navy block mb-1">Tahun ke-1 (Fondasi Akademik & Adaptasi Kampus):</span>
                  <input type="text" id="editRm1" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-teladan-navy font-medium" placeholder="Contoh: Fokus IPK > 3.6, aktif organisasi minat keilmuan...">
                </div>
                <div>
                  <span class="text-[11px] font-bold text-teladan-navy block mb-1">Tahun ke-2 (Eksplorasi Keilmuan, Riset & Sertifikasi):</span>
                  <input type="text" id="editRm2" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-teladan-navy font-medium" placeholder="Contoh: Mengambil sertifikasi kompetensi, proyek riset lab, kompetisi nasional...">
                </div>
                <div>
                  <span class="text-[11px] font-bold text-teladan-navy block mb-1">Tahun ke-3 (Pengembangan Profesional & Pengalaman Industri):</span>
                  <input type="text" id="editRm3" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-teladan-navy font-medium" placeholder="Contoh: Program IISMA pertukaran pelajar luar negeri atau magang industri (MSIB)...">
                </div>
                <div>
                  <span class="text-[11px] font-bold text-teladan-navy block mb-1">Tahun ke-4 (Penyelesaian Skripsi & Transisi Karier):</span>
                  <input type="text" id="editRm4" class="w-full p-2.5 text-xs rounded-xl border border-slate-300 focus:outline-none focus:ring-2 focus:ring-teladan-navy font-medium" placeholder="Contoh: Sidang skripsi tepat waktu, bangun portofolio profesional, rekrutmen kerja...">
                </div>
              </div>

              <div class="flex items-center space-x-2 pt-2 border-t border-slate-200">
                <button type="button" onclick="saveRoadmapEdit()" class="px-5 py-2 rounded-xl bg-teladan-navy hover:bg-teladan-navyDark text-white font-bold text-xs shadow transition">Simpan Rencana Karier</button>
                <button type="button" onclick="toggleRoadmapEdit(false)" class="px-4 py-2 rounded-xl border border-slate-300 hover:bg-slate-100 text-slate-700 font-bold text-xs transition">Batal</button>
              </div>
            </div>"""

    if old_rm_edit_area in content:
        content = content.replace(old_rm_edit_area, new_rm_edit_area)

    # 6. Replace closeSplashScreen & window.onload
    old_splash_js_target = """    function closeSplashScreen() {
      if (countdownInterval) {
        clearInterval(countdownInterval);
        countdownInterval = null;
      }
      const splash = document.getElementById('splashScreen');
      if (splash) {
        splash.style.opacity = '0';
        setTimeout(() => {
          splash.style.display = 'none';
        }, 800);
      }
    }

    // Start auto-countdown on window load
    window.onload = function() {
      const timerEl = document.getElementById('countdownTimer');
      countdownInterval = setInterval(() => {
        countdownSec--;
        if (timerEl) timerEl.textContent = countdownSec;
        if (countdownSec <= 0) {
          closeSplashScreen();
        }
      }, 1000);

      // Inisialisasi awal tabel rapor paket MIPA
      loadPresetRapor('mipa', true);
    };"""

    new_splash_js = """    function closeSplashScreen() {
      // Splash screen dinonaktifkan agar langsung menampilkan formulir login
    }

    // Inisialisasi pada saat dokumen termuat
    window.onload = function() {
      // Pastikan tampilan awal langsung menuju login bersih tanpa header
      navigateTo('login');

      // Inisialisasi awal tabel rapor paket MIPA
      loadPresetRapor('mipa', true);
    };"""

    content = content.replace(old_splash_js_target, new_splash_js)

    # 7. Replace navigateTo(viewName)
    old_nav_target = """    // Page / View Navigation
    function navigateTo(viewName) {
      const views = ['login', 'siswa', 'bk', 'admin'];
      views.forEach(v => {
        const el = document.getElementById(`view-${v}`);
        if (el) el.classList.add('hidden');
      });

      const target = document.getElementById(`view-${viewName}`);
      if (target) {
        target.classList.remove('hidden');
      }

      const logoutBtn = document.getElementById('logoutBtn');
      const topStudentProfileBtn = document.getElementById('topStudentProfileBtn');

      if (viewName === 'login') {
        if (logoutBtn) logoutBtn.classList.add('hidden');
        if (topStudentProfileBtn) topStudentProfileBtn.classList.add('hidden');
      } else {
        if (logoutBtn) logoutBtn.classList.remove('hidden');
        if (viewName === 'siswa') {
          if (topStudentProfileBtn) topStudentProfileBtn.classList.remove('hidden');
        } else {
          if (topStudentProfileBtn) topStudentProfileBtn.classList.add('hidden');
        }
      }

      window.scrollTo({ top: 0, behavior: 'smooth' });
    }"""

    new_nav_target = """    // Page / View Navigation
    function navigateTo(viewName) {
      const views = ['login', 'siswa', 'bk', 'admin'];
      views.forEach(v => {
        const el = document.getElementById(`view-${v}`);
        if (el) el.classList.add('hidden');
      });

      const target = document.getElementById(`view-${viewName}`);
      if (target) {
        target.classList.remove('hidden');
      }

      const mainAppHeader = document.getElementById('mainAppHeader');
      const logoutBtn = document.getElementById('logoutBtn');
      const topStudentProfileBtn = document.getElementById('topStudentProfileBtn');

      if (viewName === 'login') {
        // Pada halaman login, sembunyikan seluruh navbar atas agar bersih sesuai foto referensi
        if (mainAppHeader) mainAppHeader.classList.add('hidden');
        if (logoutBtn) logoutBtn.classList.add('hidden');
        if (topStudentProfileBtn) {
          topStudentProfileBtn.classList.add('hidden');
          topStudentProfileBtn.classList.remove('flex');
        }
      } else {
        // Tampilkan navbar atas setelah pengguna berhasil login
        if (mainAppHeader) mainAppHeader.classList.remove('hidden');
        if (logoutBtn) logoutBtn.classList.remove('hidden');
        if (viewName === 'siswa') {
          if (topStudentProfileBtn) {
            topStudentProfileBtn.classList.remove('hidden');
            topStudentProfileBtn.classList.add('flex');
          }
        } else {
          if (topStudentProfileBtn) {
            topStudentProfileBtn.classList.add('hidden');
            topStudentProfileBtn.classList.remove('flex');
          }
        }
      }

      window.scrollTo({ top: 0, behavior: 'smooth' });
    }"""

    content = content.replace(old_nav_target, new_nav_target)

    # 8. Don't auto-fill demo credentials on role change
    old_switch_target = """      if (role === 'siswa') {
        if (noticeTitle) noticeTitle.textContent = 'Khusus Siswa Kelas XII Teladan';
        if (noticeDesc) noticeDesc.innerHTML = 'Belum aktivasi akun? Gunakan tombol <b>Aktivasi Akun Baru</b> di bawah sesuai alur flowchart.';
        if (lblUsername) lblUsername.textContent = 'Nama Siswa / Username';
        if (btnAktivasi) btnAktivasi.classList.remove('hidden');
        fillDemoCredentials('siswa');
      } else if (role === 'bk') {
        if (noticeTitle) noticeTitle.textContent = 'Portal Khusus Guru BK';
        if (noticeDesc) noticeDesc.textContent = 'Akses monitoring dan pendampingan rencana studi seluruh siswa kelas XII.';
        if (lblUsername) lblUsername.textContent = 'NIP / Akun Guru BK';
        if (btnAktivasi) btnAktivasi.classList.add('hidden');
        fillDemoCredentials('bk');
      } else if (role === 'admin') {
        if (noticeTitle) noticeTitle.textContent = 'Portal Administrator Sistem';
        if (noticeDesc) noticeDesc.textContent = 'Kelola master data, akun pengguna, materi referensi, dan bank soal.';
        if (lblUsername) lblUsername.textContent = 'Username Admin';
        if (btnAktivasi) btnAktivasi.classList.add('hidden');
        fillDemoCredentials('admin');
      }"""

    new_switch_target = """      if (role === 'siswa') {
        if (noticeTitle) noticeTitle.textContent = 'Khusus Siswa Kelas XII Teladan';
        if (noticeDesc) noticeDesc.innerHTML = 'Belum aktivasi akun? Gunakan tombol <b>Aktivasi Akun Baru</b> di bawah sesuai alur flowchart.';
        if (lblUsername) lblUsername.textContent = 'Nama Siswa / Username';
        if (btnAktivasi) btnAktivasi.classList.remove('hidden');
      } else if (role === 'bk') {
        if (noticeTitle) noticeTitle.textContent = 'Portal Khusus Guru BK';
        if (noticeDesc) noticeDesc.textContent = 'Akses monitoring dan pendampingan rencana studi seluruh siswa kelas XII.';
        if (lblUsername) lblUsername.textContent = 'NIP / Akun Guru BK';
        if (btnAktivasi) btnAktivasi.classList.add('hidden');
      } else if (role === 'admin') {
        if (noticeTitle) noticeTitle.textContent = 'Portal Administrator Sistem';
        if (noticeDesc) noticeDesc.textContent = 'Kelola master data, akun pengguna, materi referensi, dan bank soal.';
        if (lblUsername) lblUsername.textContent = 'Username Admin';
        if (btnAktivasi) btnAktivasi.classList.add('hidden');
      }"""

    content = content.replace(old_switch_target, new_switch_target)

    # 9. Add Roadmap Helper Functions
    old_rm_js_hook = "    // Roadmap Inline Editing (Decision: Ubah Draf?)"
    new_rm_js_hook = """    // Fungsi Bantuan Pemilihan Mode Roadmap (Template Rekomendasi Sistem vs Tulis Mandiri dari Nol)
    function applySystemRoadmapRecommendation() {
      document.getElementById('editRm1').value = "Fokus IPK > 3.6 di program studi pilihan, kuasai konsep dasar keilmuan, dan aktif di organisasi minat keilmuan.";
      document.getElementById('editRm2').value = "Mengikuti magang riset laboratorium, sertifikasi kompetensi industri, dan berpartisipasi dalam kompetisi karya tulis / inovasi nasional.";
      document.getElementById('editRm3').value = "Program pertukaran pelajar internasional (IISMA) atau magang industri terakreditasi MSIB di perusahaan multinasional / BUMN.";
      document.getElementById('editRm4').value = "Penyelesaian Skripsi / Tugas Akhir tepat waktu dengan publikasi, penyusunan portofolio profesional, dan rekrutmen kerja / studi lanjut S2.";
      showNotification('Template rekomendasi sistem berhasil dimuat ke dalam formulir!');
    }

    function clearRoadmapForm() {
      document.getElementById('editRm1').value = "";
      document.getElementById('editRm2').value = "";
      document.getElementById('editRm3').value = "";
      document.getElementById('editRm4').value = "";
      const f1 = document.getElementById('editRm1');
      if (f1) f1.focus();
      showNotification('Formulir telah dikosongkan. Silakan isi rencana target karier mandiri Anda!');
    }

    // Roadmap Inline Editing (Decision: Ubah Draf?)"""

    if old_rm_js_hook in content and "applySystemRoadmapRecommendation" not in content:
        content = content.replace(old_rm_js_hook, new_rm_js_hook)

    # Validate div balance
    opens = len(re.findall(r'<div\b[^>]*>', content))
    closes = len(re.findall(r'</div>', content))
    assert opens == closes, f"Unbalanced divs in {filepath}! {opens} vs {closes}"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully processed {filepath} (len={len(content)}, divs={opens})")

transform_file('backend/templates/index.html')
transform_file('career_planning_sman_3_jakarta.html')
print("All files updated successfully!")
