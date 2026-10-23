with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Check what lines we are replacing
qa_target = """          <!-- Flowchart Step: Pilih Pertanyaan Q&A (Disediakan Sistem) & AI Menjawab -->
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

print("qa_target in content?", qa_target in content)
