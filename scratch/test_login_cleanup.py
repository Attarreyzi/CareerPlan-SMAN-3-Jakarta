import re
from bs4 import BeautifulSoup

with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Check Splash Screen block
splash_start = '  <!-- SPLASH SCREEN OVERLAY -->'
splash_end = '  <!-- TOP NAVIGATION BAR -->'

assert splash_start in content, "splash_start not found!"
assert splash_end in content, "splash_end not found!"

s_idx = content.find(splash_start)
e_idx = content.find(splash_end, s_idx)
content = content[:s_idx] + content[e_idx:]

# 2. Check Header
old_header = '<header class="bg-teladan-navy text-white sticky top-0 z-40 shadow-md border-b-2 border-teladan-sky/40">'
new_header = '<header id="mainAppHeader" class="hidden bg-teladan-navy text-white sticky top-0 z-40 shadow-md border-b-2 border-teladan-sky/40">'
assert old_header in content, "old_header not found!"
content = content.replace(old_header, new_header)

# 3. Check topStudentProfileBtn
old_btn = '<button id="topStudentProfileBtn" onclick="jumpToSiswaStep(0)" class="hidden sm:flex items-center space-x-2 px-3 py-1.5 rounded-xl bg-white/15 hover:bg-white/25 border border-white/20 text-xs font-bold text-white transition hover:scale-105" title="Buka Halaman Akun & Profil Siswa">'
new_btn = '<button id="topStudentProfileBtn" onclick="jumpToSiswaStep(0)" class="hidden items-center space-x-2 px-3 py-1.5 rounded-xl bg-white/15 hover:bg-white/25 border border-white/20 text-xs font-bold text-white transition hover:scale-105" title="Buka Halaman Akun & Profil Siswa">'
assert old_btn in content, "old_btn not found!"
content = content.replace(old_btn, new_btn)

# 4. Check view-login container centering
old_view_login = '<section id="view-login" class="animate-slide-up w-full max-w-6xl mx-auto my-4 sm:my-8">'
new_view_login = '<section id="view-login" class="animate-slide-up w-full max-w-6xl mx-auto min-h-[calc(100vh-6rem)] flex items-center justify-center py-4 sm:py-8">'
assert old_view_login in content, "old_view_login not found!"
content = content.replace(old_view_login, new_view_login)

# 5. Check JS window.onload & closeSplashScreen
old_onload_start = '    // Start auto-countdown on window load\n    window.onload = function() {'
assert old_onload_start in content, "old_onload_start not found!"

# Replace closeSplashScreen and window.onload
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
      // Splash screen dinonaktifkan agar langsung menampilkan formulir autentikasi login
    }

    // Inisialisasi pada saat dokumen termuat
    window.onload = function() {
      // Pastikan tampilan awal langsung menuju login bersih
      navigateTo('login');

      // Inisialisasi awal tabel rapor paket MIPA
      loadPresetRapor('mipa', true);
    };"""

assert old_splash_js_target in content, "old_splash_js_target not found!"
content = content.replace(old_splash_js_target, new_splash_js)

# 6. Check navigateTo(viewName)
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

assert old_nav_target in content, "old_nav_target not found!"
content = content.replace(old_nav_target, new_nav_target)

# 7. Don't auto-fill demo credentials on role change or initial load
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

assert old_switch_target in content, "old_switch_target not found!"
content = content.replace(old_switch_target, new_switch_target)

# Validate div balance
opens = len(re.findall(r'<div\b[^>]*>', content))
closes = len(re.findall(r'</div>', content))
print(f"Div balance: <div={opens}, </div={closes}, diff={opens - closes}")
assert opens == closes, f"Unbalanced divs! {opens} vs {closes}"

# Validate steps
soup = BeautifulSoup(content, 'html.parser')
steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s in steps:
    el = soup.find('div', {'id': s})
    assert el is not None, f"Missing {s}"
print("All steps found!")

# Validate header
hdr = soup.find('header', {'id': 'mainAppHeader'})
assert hdr is not None, "Header with id 'mainAppHeader' not found!"
print("Header id=mainAppHeader confirmed!")

print("TEST COMPLETED SUCCESSFULLY!")
