with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

prestasi_upload_target = """        <div>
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

org_upload_target = """        <div>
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

print("prestasi_upload_target in content?", prestasi_upload_target in content)
print("org_upload_target in content?", org_upload_target in content)
