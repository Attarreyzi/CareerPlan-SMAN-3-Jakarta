with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

target = """          <!-- Tombol Aksi Bawah Nilai Rapor -->
          <div class="flex items-center justify-between pt-4 border-t border-slate-200 flex-wrap gap-3">
            <button type="button" onclick="jumpToSiswaStep(0)" class="px-6 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-sm transition">
              Kembali ke Profil
            </button>
            <button type="button" onclick="saveAndProceedToStep2()" class="px-7 py-3 rounded-xl bg-teladan-navy hover:bg-teladan-navyDark text-white font-bold text-sm shadow-md shadow-teladan-navy/20 flex items-center space-x-2 transition transform hover:-translate-y-0.5 active:translate-y-0">
              <span>Lanjut ke Tahap 2: Tes Minat Umum (Skala 1-5)</span>
              <i class="fa-solid fa-arrow-right text-xs"></i>
            </button>
          </div>

        </div>"""

replacement = """          <!-- Tombol Aksi Bawah Nilai Rapor -->
          <div class="flex items-center justify-between pt-4 border-t border-slate-200 flex-wrap gap-3">
            <button type="button" onclick="jumpToSiswaStep(0)" class="px-6 py-2.5 rounded-xl border border-slate-300 hover:bg-slate-50 text-slate-700 font-bold text-sm transition">
              Kembali ke Profil
            </button>
            <button type="button" onclick="saveAndProceedToStep2()" class="px-7 py-3 rounded-xl bg-teladan-navy hover:bg-teladan-navyDark text-white font-bold text-sm shadow-md shadow-teladan-navy/20 flex items-center space-x-2 transition transform hover:-translate-y-0.5 active:translate-y-0">
              <span>Lanjut ke Tahap 2: Tes Minat Umum (Skala 1-5)</span>
              <i class="fa-solid fa-arrow-right text-xs"></i>
            </button>
          </div>

        </div>
      </div>"""

assert target in content, "Target string not found in content!"
modified = content.replace(target, replacement, 1)

import re
opens = len(re.findall(r'<div\b[^>]*>', modified))
closes = len(re.findall(r'</div>', modified))
print(f"After replacement: <div count={opens}, </div count={closes}, diff={opens - closes}")

from bs4 import BeautifulSoup
soup = BeautifulSoup(modified, 'html.parser')

steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s in steps:
    el = soup.find('div', {'id': s})
    p = el.parent
    p_id = p.get('id', 'NO_ID')
    print(f"{s}: parent is <{p.name} id='{p_id}' class='{' '.join(p.get('class', []))[:40]}'>")

print("Checking view sections:")
for v in ['view-login', 'view-siswa', 'view-bk']:
    el = soup.find('section', {'id': v})
    print(f"{v}: parent is <{el.parent.name} class='{' '.join(el.parent.get('class', []))[:40]}'>")
