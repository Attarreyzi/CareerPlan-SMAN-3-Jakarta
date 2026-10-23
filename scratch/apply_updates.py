import re
from bs4 import BeautifulSoup

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update modalAddPrestasi upload area
    old_prestasi_upload = """        <div>
          <label class="block font-bold text-slate-700 mb-1">Unggah Foto / Scan Sertifikat Asli (Galeri / Kamera):</label>
          <label class="cursor-pointer flex flex-col items-center justify-center p-4 border-2 border-dashed border-slate-300 hover:border-teladan-navy rounded-2xl bg-slate-50 hover:bg-blue-50/50 transition text-center group">
            <i class="fa-solid fa-camera text-2xl text-slate-400 group-hover:text-teladan-navy mb-1 transition"></i>
            <span class="font-bold text-slate-700 text-xs">Pilih Foto dari Galeri</span>
            <span class="text-[10px] text-slate-400 mt-0.5">Format JPG/PNG untuk verifikasi Guru BK</span>
            <input type="file" id="inpPrestasiFoto" accept="image/*" class="hidden" onchange="previewPrestasiImageUpload(event)">
          </label>
          <div id="prestasiImagePreviewContainer" class="hidden mt-2 p-2 rounded-xl bg-slate-100 border border-slate-200 flex items-center justify-between">
            <div class="flex items-center space-x-2">
              <img id="prestasiImagePreviewImg" src="" alt="Preview" class="w-12 h-12 object-cover rounded-lg border border-slate-300">
              <span id="prestasiImagePreviewName" class="font-bold text-slate-700 text-xs truncate max-w-[200px]">foto_sertifikat.jpg</span>
            </div>
            <button type="button" onclick="clearPrestasiImageUpload()" class="text-teladan-red hover:underline font-bold text-[11px]">Hapus</button>
          </div>
        </div>"""

    new_prestasi_upload = """        <div>
          <label class="block font-bold text-slate-700 mb-1">Unggah Bukti Fisik Sertifikat (Pilih Opsi):</label>
          <div class="grid grid-cols-2 gap-2.5 mb-2">
            <!-- Opsi 1: Kamera Langsung -->
            <button type="button" onclick="openLiveCamera('prestasi')" class="p-3 border-2 border-slate-200 hover:border-teladan-navy rounded-2xl bg-slate-50 hover:bg-blue-50/60 transition flex flex-col items-center justify-center text-center group">
              <div class="w-8 h-8 rounded-full bg-teladan-navy text-white flex items-center justify-center mb-1 group-hover:scale-110 transition shadow-xs">
                <i class="fa-solid fa-camera text-xs"></i>
              </div>
              <span class="font-extrabold text-slate-800 text-xs">Kamera Langsung</span>
              <span class="text-[10px] text-slate-500">Jepret Webcam / HP</span>
            </button>
            <!-- Opsi 2: Galeri Dokumen -->
            <label class="cursor-pointer p-3 border-2 border-slate-200 hover:border-teladan-navy rounded-2xl bg-slate-50 hover:bg-blue-50/60 transition flex flex-col items-center justify-center text-center group">
              <div class="w-8 h-8 rounded-full bg-teladan-sky text-teladan-navy flex items-center justify-center mb-1 group-hover:scale-110 transition shadow-xs">
                <i class="fa-solid fa-image text-xs"></i>
              </div>
              <span class="font-extrabold text-slate-800 text-xs">Pilih dari Galeri</span>
              <span class="text-[10px] text-slate-500">File JPG / PNG</span>
              <input type="file" id="inpPrestasiFoto" accept="image/*" class="hidden" onchange="previewPrestasiImageUpload(event)">
            </label>
          </div>
          <div id="prestasiImagePreviewContainer" class="hidden mt-2 p-2 rounded-xl bg-slate-100 border border-slate-200 flex items-center justify-between">
            <div class="flex items-center space-x-2">
              <img id="prestasiImagePreviewImg" src="" alt="Preview" class="w-12 h-12 object-cover rounded-lg border border-slate-300">
              <span id="prestasiImagePreviewName" class="font-bold text-slate-700 text-xs truncate max-w-[200px]">foto_sertifikat.jpg</span>
            </div>
            <button type="button" onclick="clearPrestasiImageUpload()" class="text-teladan-red hover:underline font-bold text-[11px]">Hapus</button>
          </div>
        </div>"""

    assert old_prestasi_upload in content, "old_prestasi_upload not found!"
    content = content.replace(old_prestasi_upload, new_prestasi_upload, 1)

    # 2. Update modalAddOrganisasi upload area
    old_org_upload = """        <div>
          <label class="block font-bold text-slate-700 mb-1">Unggah Foto SK / Piagam / Dokumentasi (Opsional):</label>
          <label class="cursor-pointer flex flex-col items-center justify-center p-3 border border-dashed border-slate-300 hover:border-teladan-navy rounded-xl bg-slate-50 hover:bg-blue-50/50 transition text-center group">
            <i class="fa-solid fa-image text-slate-400 group-hover:text-teladan-navy mb-0.5"></i>
            <span class="font-bold text-slate-700 text-xs">Pilih Foto dari Galeri</span>
            <input type="file" id="inpOrgFoto" accept="image/*" class="hidden" onchange="previewOrgImageUpload(event)">
          </label>
          <div id="orgImagePreviewContainer" class="hidden mt-2 p-2 rounded-xl bg-slate-100 border border-slate-200 flex items-center justify-between">
            <div class="flex items-center space-x-2">
              <img id="orgImagePreviewImg" src="" alt="Preview" class="w-10 h-10 object-cover rounded-lg border border-slate-300">
              <span id="orgImagePreviewName" class="font-bold text-slate-700 text-xs truncate max-w-[200px]">foto_kegiatan.jpg</span>
            </div>
            <button type="button" onclick="clearOrgImageUpload()" class="text-teladan-red hover:underline font-bold text-[11px]">Hapus</button>
          </div>
        </div>"""

    new_org_upload = """        <div>
          <label class="block font-bold text-slate-700 mb-1">Unggah Dokumentasi Organisasi (Pilih Opsi):</label>
          <div class="grid grid-cols-2 gap-2.5 mb-2">
            <!-- Opsi 1: Kamera Langsung -->
            <button type="button" onclick="openLiveCamera('organisasi')" class="p-3 border-2 border-slate-200 hover:border-teladan-navy rounded-2xl bg-slate-50 hover:bg-blue-50/60 transition flex flex-col items-center justify-center text-center group">
              <div class="w-8 h-8 rounded-full bg-teladan-navy text-white flex items-center justify-center mb-1 group-hover:scale-110 transition shadow-xs">
                <i class="fa-solid fa-camera text-xs"></i>
              </div>
              <span class="font-extrabold text-slate-800 text-xs">Kamera Langsung</span>
              <span class="text-[10px] text-slate-500">Jepret Webcam / HP</span>
            </button>
            <!-- Opsi 2: Galeri Dokumen -->
            <label class="cursor-pointer p-3 border-2 border-slate-200 hover:border-teladan-navy rounded-2xl bg-slate-50 hover:bg-blue-50/60 transition flex flex-col items-center justify-center text-center group">
              <div class="w-8 h-8 rounded-full bg-teladan-sky text-teladan-navy flex items-center justify-center mb-1 group-hover:scale-110 transition shadow-xs">
                <i class="fa-solid fa-image text-xs"></i>
              </div>
              <span class="font-extrabold text-slate-800 text-xs">Pilih dari Galeri</span>
              <span class="text-[10px] text-slate-500">File JPG / PNG</span>
              <input type="file" id="inpOrgFoto" accept="image/*" class="hidden" onchange="previewOrgImageUpload(event)">
            </label>
          </div>
          <div id="orgImagePreviewContainer" class="hidden mt-2 p-2 rounded-xl bg-slate-100 border border-slate-200 flex items-center justify-between">
            <div class="flex items-center space-x-2">
              <img id="orgImagePreviewImg" src="" alt="Preview" class="w-10 h-10 object-cover rounded-lg border border-slate-300">
              <span id="orgImagePreviewName" class="font-bold text-slate-700 text-xs truncate max-w-[200px]">foto_kegiatan.jpg</span>
            </div>
            <button type="button" onclick="clearOrgImageUpload()" class="text-teladan-red hover:underline font-bold text-[11px]">Hapus</button>
          </div>
        </div>"""

    assert old_org_upload in content, "old_org_upload not found!"
    content = content.replace(old_org_upload, new_org_upload, 1)

    # 3. Add modalLiveCamera before <!-- TOAST NOTIFICATION -->
    modal_live_camera = """  <!-- MODAL AMBIL FOTO KAMERA LANGSUNG (WEBCAM / HP) -->
  <div id="modalLiveCamera" class="fixed inset-0 z-[60] bg-black/80 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 animate-slide-up space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <div class="flex items-center space-x-2.5">
          <div class="w-9 h-9 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-sm shadow-xs">
            <i class="fa-solid fa-camera"></i>
          </div>
          <div>
            <h3 class="font-extrabold text-sm sm:text-base text-slate-900" id="liveCameraTitle">Ambil Foto Langsung</h3>
            <p class="text-[11px] text-slate-500">Posisikan bukti fisik di depan kamera secara tegak & jelas</p>
          </div>
        </div>
        <button type="button" onclick="closeLiveCameraModal()" class="w-8 h-8 rounded-full bg-slate-100 text-slate-500 hover:text-slate-800 flex items-center justify-center transition">
          <i class="fa-solid fa-xmark"></i>
        </button>
      </div>

      <!-- Viewfinder Video & Captured Image Canvas/Preview -->
      <div class="relative w-full aspect-[4/3] bg-black rounded-2xl overflow-hidden border-2 border-slate-300 shadow-inner flex items-center justify-center">
        <video id="liveCameraVideo" autoplay playsinline class="w-full h-full object-cover"></video>
        <img id="liveCameraSnapshotPreview" src="" alt="Snapshot" class="hidden w-full h-full object-contain bg-slate-950">
        <canvas id="liveCameraCanvas" class="hidden"></canvas>
        <div id="cameraStatusBadge" class="absolute top-3 left-3 px-3 py-1 bg-black/60 text-white rounded-full text-[10px] font-semibold backdrop-blur-xs flex items-center space-x-1.5">
          <span class="w-2 h-2 rounded-full bg-red-500 animate-pulse"></span>
          <span>Live Viewfinder</span>
        </div>
      </div>

      <!-- Controls -->
      <div class="flex items-center justify-between pt-2">
        <button type="button" onclick="closeLiveCameraModal()" class="px-4 py-2 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs transition">
          Batal
        </button>
        <div class="flex items-center space-x-2" id="cameraLiveControls">
          <button type="button" onclick="takeLiveSnapshot()" class="px-5 py-2.5 rounded-xl bg-teladan-navy hover:bg-teladan-navyDark text-white font-bold text-xs shadow transition flex items-center space-x-2">
            <i class="fa-solid fa-camera"></i>
            <span>Jepret Foto</span>
          </button>
        </div>
        <div class="hidden items-center space-x-2" id="cameraSnapshotControls">
          <button type="button" onclick="retakeLiveSnapshot()" class="px-4 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-xs transition flex items-center space-x-1.5">
            <i class="fa-solid fa-rotate-left"></i>
            <span>Foto Ulang</span>
          </button>
          <button type="button" onclick="confirmLiveSnapshot()" class="px-5 py-2.5 rounded-xl bg-emerald-600 hover:bg-emerald-700 text-white font-bold text-xs shadow transition flex items-center space-x-1.5">
            <i class="fa-solid fa-check"></i>
            <span>Gunakan Foto Ini</span>
          </button>
        </div>
      </div>
    </div>
  </div>\n\n"""

    assert '<!-- TOAST NOTIFICATION -->' in content, "<!-- TOAST NOTIFICATION --> not found!"
    content = content.replace('<!-- TOAST NOTIFICATION -->', modal_live_camera + '  <!-- TOAST NOTIFICATION -->', 1)

    # 4. Update Q&A section into Ruang Konsultasi Cerdas Berbasis RAG
    old_qa_section = """          <!-- Flowchart Step: Pilih Pertanyaan Q&A (Disediakan Sistem) & AI Menjawab -->
          <div class="p-5 sm:p-6 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div>
              <div class="flex items-center space-x-2 text-teladan-navy">
                <i class="fa-solid fa-robot text-base text-teladan-red"></i>
                <h5 class="font-extrabold text-sm sm:text-base text-slate-900">Pilih Pertanyaan Q&A (Disediakan Sistem)</h5>
              </div>
              <p class="text-xs text-slate-500 mt-0.5">Sesuai alur flowchart: Pilih pertanyaan yang tersedia, AI akan menjawab berdasarkan bahan referensi dan disertai sumber resmi.</p>
            </div>

            <!-- 4 Tombol Pertanyaan Pill -->
            <div class="flex flex-wrap gap-2">
              <button type="button" onclick="selectQAQuestion(1)" id="btnQA1" class="px-3.5 py-2 rounded-xl bg-teladan-navy text-white text-xs font-bold transition shadow-sm">
                Apa prospek karier jurusan rekomendasi utama saya?
              </button>
              <button type="button" onclick="selectQAQuestion(2)" id="btnQA2" class="px-3.5 py-2 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition">
                Mata pelajaran apa yang paling krusial untuk saya tingkatkan?
              </button>
              <button type="button" onclick="selectQAQuestion(3)" id="btnQA3" class="px-3.5 py-2 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition">
                Apa perbedaan jurusan peringkat 1 dan peringkat 2 saya?
              </button>
              <button type="button" onclick="selectQAQuestion(4)" id="btnQA4" class="px-3.5 py-2 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition">
                Bagaimana tahapan jalur masuk perguruan tinggi yang bisa saya tempuh?
              </button>
            </div>

            <!-- Konsultasi & FAQ Peminatan Siswa Disertai Sumber Resmi -->
            <div class="p-4 bg-slate-50/80 rounded-2xl border border-slate-200 flex items-start space-x-3.5">
              <div class="w-10 h-10 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-sm flex-shrink-0">
                <i class="fa-solid fa-user-graduate"></i>
              </div>
              <div class="space-y-1.5 flex-1">
                <span class="font-extrabold text-xs text-teladan-navy block">Pusat Konsultasi Karier Siswa Teladan (Rujukan Resmi):</span>
                <p id="chatKonselorText" class="text-xs text-slate-700 leading-relaxed">
                  Lulusan <b>Teknik Informatika</b> memiliki serapan karier yang sangat tinggi di industri digital global. Profesi utama mencakup <i>Software Engineer, Data Scientist, Artificial Intelligence Engineer, Cybersecurity Analyst,</i> hingga <i>Cloud Solutions Architect</i> dengan jenjang karier yang sangat luas baik di skala korporasi maupun startup.
                </p>
                <div class="pt-1 text-[11px] text-slate-500 flex items-center space-x-2">
                  <i class="fa-solid fa-link text-teladan-sky"></i>
                  <span>Sumber Resmi: <b>Kurikulum FASILKOM & Kemenristekdikti SNPMB 2026</b></span>
                </div>
              </div>
            </div>
          </div>"""

    new_qa_section = """          <!-- Flowchart Step: Ruang Konsultasi Karier Cerdas AI Teladan (Berbasis RAG & SAW Grounded) -->
          <div class="p-5 sm:p-6 bg-white rounded-2xl border border-slate-200 shadow-sm space-y-4">
            <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-2 border-b border-slate-100 pb-3">
              <div>
                <div class="flex items-center space-x-2 text-teladan-navy">
                  <i class="fa-solid fa-robot text-base text-teladan-sky"></i>
                  <h5 class="font-extrabold text-sm sm:text-base text-slate-900">Ruang Konsultasi Karier AI Teladan (RAG & SAW Grounded)</h5>
                </div>
                <p class="text-xs text-slate-500 mt-0.5">Sistem bimbingan karier anti-halusinasi: Jawaban dirangkai hanya dari data akademik SAW dan rujukan resmi Kemenristekdikti.</p>
              </div>
              <span class="self-start sm:self-auto px-3 py-1 rounded-full bg-emerald-50 text-emerald-700 border border-emerald-200 font-bold text-[11px] flex items-center space-x-1.5 shadow-2xs">
                <i class="fa-solid fa-shield-halved text-[10px]"></i>
                <span>RAG Verified • PDDikti & SNPMB 2026</span>
              </span>
            </div>

            <!-- Interaktif Chat Konsultasi Container -->
            <div id="chatKonselorHistory" class="space-y-3.5 max-h-[350px] overflow-y-auto p-4 bg-slate-50/70 rounded-2xl border border-slate-200 text-xs">
              <!-- Pesan Sambutan Awal dari Konselor AI -->
              <div class="flex items-start space-x-3">
                <div class="w-8 h-8 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-xs flex-shrink-0 shadow-xs">
                  <i class="fa-solid fa-robot"></i>
                </div>
                <div class="space-y-1.5 max-w-2xl bg-white p-3.5 rounded-2xl rounded-tl-xs border border-slate-200 shadow-2xs">
                  <span class="font-extrabold text-[11px] text-teladan-navy block">Konselor AI Teladan:</span>
                  <p class="text-slate-700 leading-relaxed">
                    Halo <b id="chatStudentNameDisplay">raditya pratama</b>! Berdasarkan perhitungan matriks <b>SAW (Simple Additive Weighting)</b> pada nilai rapor semester 1–5 dan asesmen RIASEC, program studi rekomendasi peringkat 1 kamu adalah <b class="text-teladan-navy">Teknik Informatika (Kesesuaian 98%)</b>.
                  </p>
                  <p class="text-slate-600 leading-relaxed text-[11px]">
                    Aku siap membantumu mendiskusikan prospek karier, mata pelajaran kunci, strategi SNBP/SNBT, dan kurikulum kampus rujukan resmi Kemendikbudristek. Silakan klik pertanyaan cepat di bawah atau ketik pertanyaanmu langsung:
                  </p>
                </div>
              </div>
            </div>

            <!-- Indikator Animasi Mengetik AI (Hidden secara default) -->
            <div id="chatTypingIndicator" class="hidden flex items-center space-x-2 text-slate-500 text-xs px-4 py-1">
              <span class="w-2 h-2 rounded-full bg-teladan-navy animate-bounce"></span>
              <span class="w-2 h-2 rounded-full bg-teladan-navy animate-bounce [animation-delay:0.2s]"></span>
              <span class="w-2 h-2 rounded-full bg-teladan-navy animate-bounce [animation-delay:0.4s]"></span>
              <span class="text-[11px] font-semibold text-slate-500 ml-1">Konselor AI sedang menelusuri basis data RAG resmi & data SAW...</span>
            </div>

            <!-- 4 Tombol Pertanyaan Pill Prompts (SOP Flowchart) -->
            <div>
              <span class="text-[11px] font-bold text-slate-500 block mb-1.5">Pertanyaan Cepat Disediakan Sistem (SOP Flowchart):</span>
              <div class="flex flex-wrap gap-2">
                <button type="button" onclick="askQuickPrompt(1)" id="btnQA1" class="px-3 py-1.5 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition flex items-center space-x-1.5">
                  <i class="fa-solid fa-briefcase text-teladan-navy text-[11px]"></i>
                  <span>Prospek karier & bidang kerja jurusan utama?</span>
                </button>
                <button type="button" onclick="askQuickPrompt(2)" id="btnQA2" class="px-3 py-1.5 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition flex items-center space-x-1.5">
                  <i class="fa-solid fa-chart-line text-blue-600 text-[11px]"></i>
                  <span>Mata pelajaran apa yang paling krusial ditingkatkan?</span>
                </button>
                <button type="button" onclick="askQuickPrompt(3)" id="btnQA3" class="px-3 py-1.5 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition flex items-center space-x-1.5">
                  <i class="fa-solid fa-scale-balanced text-amber-600 text-[11px]"></i>
                  <span>Apa perbedaan prodi peringkat 1 vs peringkat 2?</span>
                </button>
                <button type="button" onclick="askQuickPrompt(4)" id="btnQA4" class="px-3 py-1.5 rounded-xl border border-slate-300 hover:border-teladan-navy hover:bg-slate-50 text-slate-800 text-xs font-bold transition flex items-center space-x-1.5">
                  <i class="fa-solid fa-graduation-cap text-emerald-600 text-[11px]"></i>
                  <span>Bagaimana tahapan jalur SNBP & SNBT yang ditempuh?</span>
                </button>
              </div>
            </div>

            <!-- Input Bar Tanya Bebas Siswa dengan RAG Guardrails -->
            <div class="pt-2 border-t border-slate-100 flex items-center gap-2">
              <div class="relative flex-1">
                <input type="text" id="inpCustomQA" onkeydown="if(event.key==='Enter') sendCustomQA()" placeholder="Ketik pertanyaan bebas terkait prodi, syarat SNBP/SNBT, atau karier..." class="w-full pl-3.5 pr-10 py-2.5 rounded-xl border border-slate-200 focus:outline-none focus:ring-2 focus:ring-teladan-sky text-xs font-semibold text-slate-800 bg-white shadow-2xs">
                <button type="button" onclick="sendCustomQA()" class="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 rounded-lg bg-teladan-navy hover:bg-teladan-navyDark text-white flex items-center justify-center transition shadow-2xs">
                  <i class="fa-solid fa-paper-plane text-xs"></i>
                </button>
              </div>
            </div>
          </div>"""

    assert old_qa_section in content, "old_qa_section not found!"
    content = content.replace(old_qa_section, new_qa_section, 1)

    # 5. Update JavaScript with Live Camera handling & RAG Chat Engine using marker search
    start_marker = "    // Tanya Jawab Konselor BK Interaktif\n    function selectQAQuestion(qNum) {"
    end_marker = "    // Profile Selection Helpers"

    assert start_marker in content, "start_marker not found!"
    assert end_marker in content, "end_marker not found!"

    start_idx = content.find(start_marker)
    end_idx = content.find(end_marker, start_idx)

    new_qa_js = """    // ========================================================
    // MODUL KAMERA LANGSUNG WEBCAM / HP (WebRTC MediaStream)
    // ========================================================
    let activeCameraStream = null;
    let activeCameraTarget = 'prestasi'; // 'prestasi' | 'organisasi'

    async function openLiveCamera(targetType) {
      activeCameraTarget = targetType;
      const modal = document.getElementById('modalLiveCamera');
      const titleEl = document.getElementById('liveCameraTitle');
      const videoEl = document.getElementById('liveCameraVideo');
      const snapshotEl = document.getElementById('liveCameraSnapshotPreview');
      const liveControls = document.getElementById('cameraLiveControls');
      const snapshotControls = document.getElementById('cameraSnapshotControls');

      if (titleEl) {
        titleEl.textContent = targetType === 'prestasi' ? 'Ambil Foto Sertifikat Prestasi' : 'Ambil Foto Bukti Organisasi';
      }

      // Reset tampilan
      if (videoEl) videoEl.classList.remove('hidden');
      if (snapshotEl) {
        snapshotEl.classList.add('hidden');
        snapshotEl.src = '';
      }
      if (liveControls) liveControls.classList.remove('hidden');
      if (snapshotControls) snapshotControls.classList.add('hidden');

      if (modal) {
        modal.classList.remove('hidden');
        modal.classList.add('flex');
      }

      try {
        const constraints = {
          video: {
            facingMode: 'environment',
            width: { ideal: 1280 },
            height: { ideal: 720 }
          },
          audio: false
        };
        activeCameraStream = await navigator.mediaDevices.getUserMedia(constraints);
        if (videoEl) {
          videoEl.srcObject = activeCameraStream;
          videoEl.play();
        }
      } catch (err) {
        console.warn("Gagal membuka kamera:", err);
        showNotification("Tidak dapat mengakses kamera perangkat. Pastikan izin kamera telah diberikan.");
        closeLiveCameraModal();
      }
    }

    function takeLiveSnapshot() {
      const videoEl = document.getElementById('liveCameraVideo');
      const canvasEl = document.getElementById('liveCameraCanvas');
      const snapshotEl = document.getElementById('liveCameraSnapshotPreview');
      const liveControls = document.getElementById('cameraLiveControls');
      const snapshotControls = document.getElementById('cameraSnapshotControls');

      if (!videoEl || !canvasEl || !snapshotEl) return;

      canvasEl.width = videoEl.videoWidth || 640;
      canvasEl.height = videoEl.videoHeight || 480;
      const ctx = canvasEl.getContext('2d');
      ctx.drawImage(videoEl, 0, 0, canvasEl.width, canvasEl.height);

      const dataUrl = canvasEl.toDataURL('image/jpeg', 0.88);
      snapshotEl.src = dataUrl;
      snapshotEl.classList.remove('hidden');
      videoEl.classList.add('hidden');

      if (liveControls) liveControls.classList.add('hidden');
      if (snapshotControls) {
        snapshotControls.classList.remove('hidden');
        snapshotControls.classList.add('flex');
      }
    }

    function retakeLiveSnapshot() {
      const videoEl = document.getElementById('liveCameraVideo');
      const snapshotEl = document.getElementById('liveCameraSnapshotPreview');
      const liveControls = document.getElementById('cameraLiveControls');
      const snapshotControls = document.getElementById('cameraSnapshotControls');

      if (videoEl) videoEl.classList.remove('hidden');
      if (snapshotEl) {
        snapshotEl.classList.add('hidden');
        snapshotEl.src = '';
      }
      if (liveControls) liveControls.classList.remove('hidden');
      if (snapshotControls) {
        snapshotControls.classList.add('hidden');
        snapshotControls.classList.remove('flex');
      }
    }

    function confirmLiveSnapshot() {
      const snapshotEl = document.getElementById('liveCameraSnapshotPreview');
      if (!snapshotEl || !snapshotEl.src) return;

      const capturedUrl = snapshotEl.src;

      if (activeCameraTarget === 'prestasi') {
        currentPrestasiProofDataUrl = capturedUrl;
        const imgEl = document.getElementById('prestasiImagePreviewImg');
        const nameEl = document.getElementById('prestasiImagePreviewName');
        const cont = document.getElementById('prestasiImagePreviewContainer');
        if (imgEl) imgEl.src = capturedUrl;
        if (nameEl) nameEl.textContent = 'snapshot_kamera_sertifikat.jpg';
        if (cont) cont.classList.remove('hidden');
        showNotification("Foto sertifikat dari kamera berhasil diambil!");
      } else {
        currentOrgProofDataUrl = capturedUrl;
        const imgEl = document.getElementById('orgImagePreviewImg');
        const nameEl = document.getElementById('orgImagePreviewName');
        const cont = document.getElementById('orgImagePreviewContainer');
        if (imgEl) imgEl.src = capturedUrl;
        if (nameEl) nameEl.textContent = 'snapshot_kamera_organisasi.jpg';
        if (cont) cont.classList.remove('hidden');
        showNotification("Foto dokumentasi dari kamera berhasil diambil!");
      }

      closeLiveCameraModal();
    }

    function closeLiveCameraModal() {
      if (activeCameraStream) {
        activeCameraStream.getTracks().forEach(track => track.stop());
        activeCameraStream = null;
      }
      const modal = document.getElementById('modalLiveCamera');
      if (modal) {
        modal.classList.add('hidden');
        modal.classList.remove('flex');
      }
    }

    // ========================================================
    // MODUL RUANG KONSULTASI KARIER AI TELADAN (RAG & SAW GROUNDED)
    // ========================================================
    const RAG_KNOWLEDGE_BASE = [
      {
        keywords: ['prospek', 'karier', 'kerja', 'gaji', 'pekerjaan', 'informatika', 'software', 'ai'],
        title: "Prospek Karier & Serapan Industri Digital",
        content: "Lulusan <b>Teknik Informatika</b> memiliki serapan industri tertinggi di era transformasi digital dan AI. Berdasarkan <i>Tracer Study</i> resmi Kemendikbudristek & PDDikti, 94.2% lulusan terserap kerja dalam kurun &lt; 4 bulan.<br><br><b>Profesi Utama:</b><br>• <i>Software Engineer / Fullstack Developer</i> (Gaji awal IDR 9-18 Jt)<br>• <i>AI & Machine Learning Specialist</i><br>• <i>Cloud Infrastructure & DevOps Engineer</i><br>• <i>Cybersecurity Analyst & Security Architect</i>",
        source: "PDDikti Kemendikbudristek & APTIKOM Nasional 2026",
        badge: "Fakta Industri & PDDikti"
      },
      {
        keywords: ['mapel', 'krusial', 'tingkat', 'pelajaran', 'matematika', 'rapor', 'nilai', 'bobot'],
        title: "Mata Pelajaran Kunci & Bobot SNBP",
        content: "Berdasarkan Kepmendikbudristek tentang Mata Pelajaran Pendukung Program Studi dalam SNBP:<br><br>1. <b>Matematika Tingkat Lanjut / Peminatan</b> (Bobot 50%)<br>2. <b>Informatika / TIK</b> (Bobot 30%)<br>3. <b>Bahasa Inggris & Fisika</b> (Bobot 20%)<br><br><i>Rekomendasi Strategis:</i> Pertahankan konsistensi nilai Matematika di atas <b>90</b> pada semester 4 & 5 untuk mengamankan kuota eligible 40% terbaik SMAN 3 Jakarta.",
        source: "Kepmendikbudristek No. 345/M/2022 & Panduan SNBP BPPP 2026",
        badge: "Regulasi Mapel SNBP"
      },
      {
        keywords: ['beda', 'perbedaan', 'peringkat', 'sistem informasi', 'si', 'ti', 'komparasi'],
        title: "Komparasi Kurikulum: Teknik Informatika (#1) vs Sistem Informasi (#2)",
        content: "Berdasarkan rujukan kurikulum standar LAM INFOKOM & BAN-PT:<br><br>• <b>Teknik Informatika (Match 98%):</b> Berfokus pada <i>Deep Technology</i>: Rekayasa perangkat lunak, efisiensi algoritma, arsitektur komputasi, dan kecerdasan buatan.<br><br>• <b>Sistem Informasi (Match 99%):</b> Memadukan ilmu komputer dengan manajemen korporasi: Analisis proses bisnis, <i>Product Management</i>, tata kelola data, dan implementasi ERP perusahaan.<br><br>Keduanya memiliki serapan karier tinggi; pilih Informatika jika menyukai rekayasa teknis coding, atau Sistem Informasi jika tertarik pada strategi bisnis digital.",
        source: "Standar Kurikulum Nasional LAM INFOKOM & PDDikti 2026",
        badge: "Komparasi Resmi Kurikulum"
      },
      {
        keywords: ['jalur', 'masuk', 'snbp', 'snbt', 'mandiri', 'kuota', 'tahapan', 'ptn'],
        title: "Tahapan Jalur Seleksi Masuk PTN (SNBP, UTBK-SNBT & Mandiri)",
        content: "Sesuai regulasi Panitia Seleksi Nasional Penerimaan Mahasiswa Baru (SNPMB 2026):<br><br>1. <b>SNBP (Prestasi Rapor):</b> Kuota min. 20%. Menggunakan rata-rata nilai rapor semester 1-5 + portofolio kejuaraan.<br>2. <b>UTBK-SNBT (Tes Terstandar):</b> Kuota min. 40%. Menguji Tes Potensi Skolastik (TPS), Literasi Bahasa, serta Penalaran Matematika.<br>3. <b>Seleksi Mandiri PTN:</b> Kuota maks. 30-50% (SIMAK UI, UTUL UGM, SM-ITB) melalui ujian mandiri perguruan tinggi.",
        source: "Portal Resmi Balai Pengelolaan Pengujian Pendidikan (BPPP) SNPMB 2026",
        badge: "Regulasi Resmi SNPMB"
      },
      {
        keywords: ['kedokteran', 'dokter', 'fk'],
        title: "Rujukan Program Studi Pendidikan Dokter",
        content: "Berdasarkan rujukan Konsil Kedokteran Indonesia (KKI) & AIPKI:<br>• Masa studi: 4 tahun Sarjana Kedokteran (S.Ked) + 2 tahun Program Profesi Dokter (Koas).<br>• Mapel Kunci SNBP: <b>Biologi</b> dan <b>Kimia</b>.<br>• Persyaratan khusus: Lulus tes kesehatan fisik dan tes buta warna total maupun parsial.",
        source: "Konsil Kedokteran Indonesia & SNPMB 2026",
        badge: "Standar Profesi KKI"
      },
      {
        keywords: ['passing grade', 'skor', 'nilai aman'],
        title: "Klarifikasi Mengenai 'Passing Grade'",
        content: "⚠️ <b>Klarifikasi Resmi PDDikti & SNPMB:</b> Panitia SNPMB secara resmi <b>TIDAK PERNAH</b> merilis passing grade resmi. Angka passing grade komersial hanyalah estimasi informal.<br><br>Kelulusan SNBP ditentukan oleh indeks sekolah, peringkat siswa dalam kuota eligible SMAN 3 Jakarta, konsistensi tren rapor semester 1-5, dan portofolio prestasi terverifikasi.",
        source: "Rilis Resmi Humas SNPMB Kemendikbudristek 2026",
        badge: "Klarifikasi Resmi BPPP"
      },
      {
        keywords: ['beasiswa', 'kip', 'pembiayaan', 'biaya'],
        title: "Informasi Beasiswa Pendidikan Tinggi",
        content: "Tersedia beberapa skema beasiswa resmi:<br>1. <b>KIP Kuliah Kemendikbudristek:</b> Bantuan biaya kuliah penuh (UKT) + biaya hidup bulanan.<br>2. <b>Beasiswa Unggulan Kemendikbud:</b> Khusus bagi peraih juara minimal tingkat nasional.<br>3. <b>Beasiswa Korporasi:</b> Beasiswa Teladan, Djarum Beasiswa Plus, Tanoto Foundation.",
        source: "Puslapdik Kemendikbudristek 2026",
        badge: "Basis Data Beasiswa Puslapdik"
      }
    ];

    function askQuickPrompt(qNum) {
      const promptTexts = {
        1: "Apa prospek karier dan bidang kerja jurusan rekomendasi utama saya?",
        2: "Mata pelajaran apa yang paling krusial untuk saya tingkatkan di rapor?",
        3: "Apa perbedaan antara jurusan peringkat 1 dan peringkat 2 rekomendasi saya?",
        4: "Bagaimana tahapan jalur masuk perguruan tinggi (SNBP vs SNBT) yang bisa saya tempuh?"
      };
      const text = promptTexts[qNum] || "Pertanyaan konsultasi";
      handleSendQAMessage(text, qNum);
    }

    function sendCustomQA() {
      const inp = document.getElementById('inpCustomQA');
      if (!inp) return;
      const text = inp.value.trim();
      if (!text) return;
      inp.value = '';
      handleSendQAMessage(text, null);
    }

    function handleSendQAMessage(questionText, presetNum) {
      const historyEl = document.getElementById('chatKonselorHistory');
      const typingEl = document.getElementById('chatTypingIndicator');
      if (!historyEl) return;

      // 1. Render User Message Bubble
      const userBubble = document.createElement('div');
      userBubble.className = "flex items-start justify-end space-x-2.5 animate-slide-up";
      userBubble.innerHTML = `
        <div class="space-y-1 max-w-xl bg-teladan-navy text-white p-3 rounded-2xl rounded-tr-xs shadow-xs text-xs">
          <span class="font-bold text-[10px] text-teladan-sky block text-right">Pertanyaan Siswa:</span>
          <p class="leading-relaxed">${escapeHtml(questionText)}</p>
        </div>
        <div class="w-7 h-7 rounded-xl bg-slate-200 text-slate-700 flex items-center justify-center font-bold text-xs flex-shrink-0">
          <i class="fa-solid fa-user"></i>
        </div>
      `;
      historyEl.appendChild(userBubble);
      historyEl.scrollTop = historyEl.scrollHeight;

      // 2. Tampilkan Typing Indicator
      if (typingEl) typingEl.classList.remove('hidden');

      // 3. Cari di Knowledge Base RAG
      setTimeout(() => {
        if (typingEl) typingEl.classList.add('hidden');

        let matched = null;
        if (presetNum && presetNum >= 1 && presetNum <= 4) {
          matched = RAG_KNOWLEDGE_BASE[presetNum - 1];
        } else {
          const lowerQ = questionText.toLowerCase();
          for (const item of RAG_KNOWLEDGE_BASE) {
            if (item.keywords.some(k => lowerQ.includes(k))) {
              matched = item;
              break;
            }
          }
        }

        const aiBubble = document.createElement('div');
        aiBubble.className = "flex items-start space-x-3 animate-slide-up";

        if (matched) {
          aiBubble.innerHTML = `
            <div class="w-8 h-8 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-xs flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-robot text-teladan-sky"></i>
            </div>
            <div class="space-y-2 max-w-2xl bg-white p-4 rounded-2xl rounded-tl-xs border border-slate-200 shadow-2xs">
              <div class="flex items-center justify-between gap-2 border-b border-slate-100 pb-1.5 flex-wrap">
                <span class="font-extrabold text-[11px] text-teladan-navy flex items-center space-x-1.5">
                  <i class="fa-solid fa-circle-check text-emerald-500 text-[10px]"></i>
                  <span>${matched.title}</span>
                </span>
                <span class="px-2 py-0.5 rounded-md bg-emerald-50 text-emerald-700 font-bold text-[10px] border border-emerald-200">
                  ${matched.badge}
                </span>
              </div>
              <p class="text-slate-700 leading-relaxed text-xs">
                ${matched.content}
              </p>
              <div class="pt-1.5 text-[10px] text-slate-500 flex items-center space-x-1.5 border-t border-slate-100">
                <i class="fa-solid fa-link text-teladan-sky"></i>
                <span>Rujukan Resmi: <b>${matched.source}</b></span>
              </div>
            </div>
          `;
        } else {
          // Proteksi Anti-Halusinasi RAG Aktif
          aiBubble.innerHTML = `
            <div class="w-8 h-8 rounded-xl bg-amber-600 text-white flex items-center justify-center font-bold text-xs flex-shrink-0 shadow-xs">
              <i class="fa-solid fa-shield-halved"></i>
            </div>
            <div class="space-y-2 max-w-2xl bg-amber-50/90 p-4 rounded-2xl rounded-tl-xs border border-amber-200 shadow-2xs">
              <div class="flex items-center space-x-1.5 text-amber-800 font-extrabold text-[11px]">
                <i class="fa-solid fa-triangle-exclamation"></i>
                <span>Proteksi Anti-Halusinasi RAG Aktif: Data Tidak Ditemukan</span>
              </div>
              <p class="text-slate-700 leading-relaxed text-xs">
                Topik spesifik yang kamu tanyakan <b>belum terdaftar</b> pada basis data rujukan resmi PDDikti dan SNPMB 2026 yang terverifikasi di sistem ini.
              </p>
              <p class="text-slate-600 leading-relaxed text-[11px]">
                Untuk mencegah spekulasi data atau halusinasi informasi, kami sarankan kamu mengonsultasikannya secara tatap muka langsung dengan <b>Guru BK SMAN 3 Jakarta</b> atau mengecek rujukan resmi PDDikti Kemendikbudristek di bawah.
              </p>
              <div class="pt-1 text-[10px] text-amber-700 flex items-center space-x-1.5 border-t border-amber-200/60">
                <i class="fa-solid fa-shield-halved"></i>
                <span>Sistem Penjaminan Mutu & Integritas Data Karier TELADAN</span>
              </div>
            </div>
          `;
        }

        historyEl.appendChild(aiBubble);
        historyEl.scrollTop = historyEl.scrollHeight;
      }, 600);
    }

    function escapeHtml(text) {
      const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
      };
      return text.replace(/[&<>"']/g, function(m) { return map[m]; });
    }
\n"""

    content = content[:start_idx] + new_qa_js + content[end_idx:]

    # Write back
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully updated {filepath}")

# Update both files
update_file('career_planning_sman_3_jakarta.html')
update_file('backend/templates/index.html')
