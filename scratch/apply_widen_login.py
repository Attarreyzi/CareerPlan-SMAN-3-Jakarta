import re
from bs4 import BeautifulSoup

def widen_login(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Find the entire auth section
    start_sec = '    <!-- VIEW 1: AUTHENTICATION & LOGIN (Multi-Role) -->'
    end_sec = '    <!-- ========================================== -->\n    <!-- VIEW 2: SISWA - CAREER PLANNING DASHBOARD  -->'
    
    assert start_sec in content, "start_sec not found!"
    assert end_sec in content, "end_sec not found!"

    s_idx = content.find(start_sec)
    e_idx = content.find(end_sec)

    new_login_section = """    <!-- VIEW 1: AUTHENTICATION & LOGIN (Multi-Role) -->
    <!-- ========================================== -->
    <section id="view-login" class="animate-slide-up w-full max-w-7xl mx-auto min-h-[calc(100vh-4rem)] flex items-center justify-center p-2 sm:p-6 lg:p-8">
      
      <!-- Split-Screen Container Lebar, Elegan, & Rapi Sesuai Foto Referensi -->
      <div id="authSplitWrapper" class="w-full max-w-6xl flex flex-col lg:flex-row min-h-[620px] rounded-3xl overflow-hidden shadow-2xl border border-slate-200/90 bg-white transition-all duration-500">
        
        <!-- PANEL BIRU: Latar Gelembung & Logo SMAN 3 Jakarta Teladan -->
        <div id="authBluePanel" class="lg:w-5/12 bubble-backdrop p-8 sm:p-12 lg:p-16 flex flex-col items-center justify-center text-center relative overflow-hidden order-1 transition-all duration-500">
          <!-- Dekorasi Gelembung Bulat 3D Sesuai Foto -->
          <div class="bubble-sphere w-52 h-52 -top-10 -left-12 opacity-75"></div>
          <div class="bubble-sphere w-36 h-36 top-16 -right-10 opacity-80"></div>
          <div class="bubble-sphere w-56 h-56 -bottom-16 -left-10 opacity-70"></div>
          <div class="bubble-sphere w-40 h-40 bottom-8 -right-8 opacity-85"></div>
          <div class="bubble-sphere w-28 h-28 top-1/2 left-6 -translate-y-1/2 opacity-60"></div>

          <!-- Logo SMAN 3 Jakarta Teladan di Tengah Panel Biru -->
          <div class="relative z-10 w-48 sm:w-56 h-60 sm:h-72 filter drop-shadow-2xl animate-float">
            <svg viewBox="0 0 200 240" class="w-full h-full" fill="none" xmlns="http://www.w3.org/2000/svg">
              <!-- Outer Shield Navy Border -->
              <path d="M10 15C10 15 100 5 100 5C100 5 190 15 190 15V135C190 190 100 230 100 230C100 230 10 190 10 135V15Z" 
                    fill="#152c6b" stroke="#0d1d49" stroke-width="4"/>
              <!-- Inner Sky Blue Layer -->
              <path d="M18 22C18 22 100 13 100 13C100 13 182 22 182 22V132C182 181 100 220 100 220C100 220 18 181 18 132V22Z" 
                    fill="#70bde7"/>
              <!-- Inner Double Contour Line -->
              <path d="M26 29C26 29 100 21 100 21C100 21 174 29 174 29V129C174 172 100 208 100 208C100 208 26 172 26 129V29Z" 
                    stroke="#152c6b" stroke-width="3" fill="#88caf0"/>
              
              <!-- Text: SMAN 3 -->
              <text x="100" y="58" text-anchor="middle" font-family="'Plus Jakarta Sans', sans-serif" font-weight="900" font-size="20" fill="#152c6b" letter-spacing="1">SMAN 3</text>
              <!-- Text: JAKARTA -->
              <text x="100" y="78" text-anchor="middle" font-family="'Plus Jakarta Sans', sans-serif" font-weight="800" font-size="16" fill="#152c6b" letter-spacing="3">JAKARTA</text>
              
              <!-- Teladan Red Flower Motif -->
              <g transform="translate(100, 126)">
                <!-- Central bud -->
                <path d="M0 -22 C10 -15 14 0 0 16 C-14 0 -10 -15 0 -22Z" fill="#d32f2f" stroke="#152c6b" stroke-width="2.5"/>
                <!-- Left upper petal -->
                <path d="M-6 -6 C-24 -24 -46 -14 -42 2 C-32 10 -18 3 -6 4 Z" fill="#d32f2f" stroke="#152c6b" stroke-width="2.5"/>
                <!-- Right upper petal -->
                <path d="M6 -6 C24 -24 46 -14 42 2 C32 10 18 3 6 4 Z" fill="#d32f2f" stroke="#152c6b" stroke-width="2.5"/>
                <!-- Left wing / lower ribbon petal -->
                <path d="M-10 6 C-34 10 -52 18 -50 26 C-40 28 -24 16 -8 13 Z" fill="#d32f2f" stroke="#152c6b" stroke-width="2.5"/>
                <!-- Right wing / lower ribbon petal -->
                <path d="M10 6 C34 10 52 18 50 26 C40 28 24 16 8 13 Z" fill="#d32f2f" stroke="#152c6b" stroke-width="2.5"/>
              </g>

              <!-- Text TELADAN Curved Banner -->
              <path id="curveTeladanSplit" d="M35 186 C65 204 135 204 165 186" fill="none"/>
              <text font-family="'Plus Jakarta Sans', sans-serif" font-weight="900" font-size="15" fill="#152c6b" letter-spacing="4">
                <textPath href="#curveTeladanSplit" startOffset="50%" text-anchor="middle">TELADAN</textPath>
              </text>
            </svg>
          </div>

          <p class="relative z-10 text-xs sm:text-sm font-extrabold text-[#7cb5e8] tracking-[0.25em] mt-8 uppercase">
            SMAN 3 JAKARTA TELADAN
          </p>
        </div>

        <!-- PANEL PUTIH: Kartu Formulir Luas, Rapi & Nyaman Sesuai Foto -->
        <div id="authFormPanel" class="lg:w-7/12 bg-white p-6 sm:p-10 lg:p-14 flex flex-col justify-center order-2 transition-all duration-500">
          
          <!-- Floating Card Container Luas (Tidak Mepet) -->
          <div class="w-full max-w-[480px] sm:max-w-[500px] mx-auto auth-card-shadow rounded-2xl border border-slate-100 overflow-hidden bg-white shadow-2xl shadow-slate-300/70">
            
            <!-- Bilah Header Biru Gelap di Atas Kartu (Persis Foto) -->
            <div class="h-16 sm:h-18 bg-[#1a356e] flex items-center justify-between px-7 text-white rounded-t-2xl">
              <div class="font-extrabold text-base sm:text-lg tracking-wider flex items-center space-x-3">
                <i class="fa-solid fa-graduation-cap text-xl text-white"></i>
                <span id="authCardHeaderTitle">LOGIN</span>
              </div>
              <div class="text-xs sm:text-sm text-[#7cb5e8] font-bold tracking-[0.2em]">
                TELADAN
              </div>
            </div>

            <!-- Konten Kartu Form -->
            <div class="p-6 sm:p-8 space-y-5">
              
              <!-- FORM 1: LOGIN SISWA / GURU BK / ADMIN (Sesuai Gambar 1) -->
              <form id="formLogin" onsubmit="handleLoginSubmit(event)" class="space-y-4 sm:space-y-5">
                
                <!-- Banner Block Biru Muda Sesuai Gambar 1 -->
                <div class="p-4 rounded-2xl border border-slate-200 bg-slate-50/80 text-slate-800 flex items-center space-x-4">
                  <div class="w-11 h-11 rounded-xl bg-[#14295e] text-white flex items-center justify-center font-black text-base flex-shrink-0 shadow-sm">
                    <i class="fa-solid fa-user-check"></i>
                  </div>
                  <div>
                    <h4 class="font-extrabold text-xs sm:text-sm uppercase tracking-wide text-[#14295e]">PORTAL BIMBINGAN KARIER SISWA</h4>
                    <p class="text-xs text-slate-500 font-medium mt-0.5">Masukan nama lengkap &amp; Password dari sistem</p>
                  </div>
                </div>

                <!-- Input Username -->
                <div>
                  <input type="text" id="loginUsername" required placeholder="Username" class="w-full px-4 sm:px-5 py-3 sm:py-3.5 rounded-xl border border-blue-400 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Input Password -->
                <div>
                  <input type="password" id="loginPassword" required placeholder="Password" class="w-full px-4 sm:px-5 py-3 sm:py-3.5 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Checkbox Garis Bawah & Lupa Password -->
                <div class="flex items-center justify-between text-xs sm:text-sm pt-0.5">
                  <label class="flex items-center text-slate-600 cursor-pointer text-xs font-medium">
                    <input type="checkbox" checked class="w-4 h-4 rounded border-slate-300 text-[#14295e] focus:ring-[#14295e] mr-2">
                    Ingat sesi ini
                  </label>
                  <button type="button" onclick="showNotification('Informasi: Hubungi Administrator atau Guru BK jika lupa kata sandi')" class="text-slate-600 hover:text-[#14295e] text-xs font-semibold">
                    Lupa Password?
                  </button>
                </div>

                <!-- Dua Tombol Berdampingan: Primary Dark Navy (Login) & Secondary Light (Aktivasi) -->
                <div class="pt-2 flex items-center space-x-3.5">
                  <button type="submit" class="flex-1 py-3 sm:py-3.5 px-6 rounded-xl bg-[#14295e] hover:bg-[#0e1d45] text-white font-bold text-sm sm:text-base shadow-md hover:shadow-lg transition text-center">
                    Login
                  </button>
                  <button type="button" onclick="setAuthLayoutMode('aktivasi')" class="w-32 py-3 sm:py-3.5 px-4 rounded-xl bg-[#e6edf7] hover:bg-[#d8e3f2] text-[#14295e] font-bold text-sm sm:text-base transition text-center" title="Beralih ke formulir aktivasi akun">
                    Aktivasi
                  </button>
                </div>
              </form>

              <!-- FORM 2: AKTIVASI AKUN SISWA BARU (Sesuai Gambar 2) -->
              <form id="formAktivasiInline" onsubmit="handleInlineAktivasiSubmit(event)" class="hidden space-y-4">
                
                <!-- Banner Block Kuning/Gold Sesuai Gambar 2 -->
                <div class="p-4 rounded-2xl border border-slate-200 bg-slate-50/80 text-slate-800 flex items-center space-x-4">
                  <div class="w-11 h-11 rounded-xl bg-[#d98b2b] text-white flex items-center justify-center font-black text-base flex-shrink-0 shadow-sm">
                    <i class="fa-solid fa-key"></i>
                  </div>
                  <div>
                    <h4 class="font-extrabold text-xs sm:text-sm uppercase tracking-wide text-[#14295e]">AKTIVASI AKUN SISWA BARU</h4>
                    <p class="text-xs text-slate-500 font-medium mt-0.5">Ganti password awal sistem (Hanya 1 kali aktivasi)</p>
                  </div>
                </div>

                <!-- Input 1: Nama Siswa Terdaftar -->
                <div>
                  <input type="text" id="inlineAktNama" placeholder="Nama Siswa Terdaftar (Contoh: raditya pratama)" class="w-full px-4 sm:px-5 py-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Input 2: Kelas Siswa -->
                <div>
                  <select id="inlineAktKelas" class="w-full px-4 sm:px-5 py-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition bg-white">
                    <option value="XII MIPA 1">Kelas: XII MIPA 1</option>
                    <option value="XII MIPA 2">Kelas: XII MIPA 2</option>
                    <option value="XII MIPA 3">Kelas: XII MIPA 3</option>
                    <option value="XII IPS 1">Kelas: XII IPS 1</option>
                    <option value="XII IPS 2">Kelas: XII IPS 2</option>
                  </select>
                </div>

                <!-- Input 3: Password Awal dari Sekolah -->
                <div>
                  <input type="text" id="inlineAktPassSistem" required placeholder="Password Awal Sekolah (Contoh: TELADAN-3091)" class="w-full px-4 sm:px-5 py-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Input 4: Password Baru -->
                <div>
                  <input type="password" id="inlineAktPassBaru" required placeholder="Password Baru" class="w-full px-4 sm:px-5 py-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Input 5: Konfirmasi Password Baru -->
                <div>
                  <input type="password" id="inlineAktPassKonfirmasi" required placeholder="Konfirmasi Password Baru" class="w-full px-4 sm:px-5 py-3 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-blue-400 text-sm font-semibold text-slate-800 transition placeholder:text-slate-400">
                </div>

                <!-- Checkbox Persetujuan Sesuai Gambar 2 -->
                <div class="flex items-center text-xs sm:text-sm pt-0.5">
                  <label class="flex items-center text-slate-600 cursor-pointer text-xs font-medium">
                    <input type="checkbox" required checked class="w-4 h-4 rounded border-slate-300 text-[#14295e] focus:ring-[#14295e] mr-2">
                    Saya menyetujui aktivitas akun resmi
                  </label>
                </div>

                <!-- Dua Tombol Berdampingan: Primary Navy (Aktivasi Password) & Secondary Light (Login) -->
                <div class="pt-2 flex items-center space-x-3.5">
                  <button type="submit" class="flex-1 py-3 sm:py-3.5 px-6 rounded-xl bg-[#14295e] hover:bg-[#0e1d45] text-white font-bold text-sm sm:text-base shadow-md hover:shadow-lg transition text-center">
                    Aktivasi Password
                  </button>
                  <button type="button" onclick="setAuthLayoutMode('login')" class="w-32 py-3 sm:py-3.5 px-4 rounded-xl bg-[#e6edf7] hover:bg-[#d8e3f2] text-[#14295e] font-bold text-sm sm:text-base transition text-center" title="Kembali ke formulir login">
                    Login
                  </button>
                </div>
              </form>

            </div>
          </div>
        </div>

      </div>
    </section>

"""

    content = content[:s_idx] + new_login_section + content[e_idx:]

    # Div balance validation
    opens = len(re.findall(r'<div\b[^>]*>', content))
    closes = len(re.findall(r'</div>', content))
    assert opens == closes, f"Unbalanced divs! {opens} vs {closes}"

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully widened login in {filepath} (len={len(content)}, divs={opens})")

widen_login('backend/templates/index.html')
widen_login('career_planning_sman_3_jakarta.html')
print("All files updated successfully!")
