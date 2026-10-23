with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. New Modal Live Camera markup
modal_live_camera = """  <!-- MODAL AMBIL FOTO KAMERA LANGSUNG (WEBCAM / HP) -->
  <div id="modalLiveCamera" class="fixed inset-0 z-[60] bg-black/80 backdrop-blur-xs hidden items-center justify-center p-4">
    <div class="bg-white rounded-3xl max-w-lg w-full p-6 shadow-2xl border border-slate-200 animate-slide-up space-y-4">
      <div class="flex items-center justify-between border-b border-slate-100 pb-3">
        <div class="flex items-center space-x-2.5">
          <div class="w-9 h-9 rounded-xl bg-teladan-navy text-white flex items-center justify-center font-bold text-sm">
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

print("Modal live camera string length:", len(modal_live_camera))
