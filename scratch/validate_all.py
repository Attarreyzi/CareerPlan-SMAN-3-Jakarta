with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    backend_html = f.read()

with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    root_html = f.read()

assert backend_html == root_html, "Files are not identical!"
print(f"PASS: Both files are 100% identical ({len(backend_html)} bytes)")

import re
opens = len(re.findall(r'<div\b[^>]*>', backend_html))
closes = len(re.findall(r'</div>', backend_html))
print(f"PASS: Div tag balance: <div count={opens}, </div count={closes}, diff={opens - closes}")
assert opens == closes, f"Unbalanced divs! {opens} vs {closes}"

from bs4 import BeautifulSoup
soup = BeautifulSoup(backend_html, 'html.parser')

print("\n--- Checking Step Containers Hierarchy ---")
steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s in steps:
    el = soup.find('div', {'id': s})
    assert el is not None, f"Missing {s}"
    p = el.parent
    p_id = p.get('id', 'NO_ID')
    print(f"Step {s}: parent is <{p.name} id='{p_id}'>")

print("\n--- Checking Modals ---")
modals = ['modalAddPrestasi', 'modalAddOrganisasi', 'modalLiveCamera', 'modalPhotoPreview']
for m in modals:
    el = soup.find('div', {'id': m})
    assert el is not None, f"Missing {m}"
    print(f"Modal {m}: FOUND!")

print("\n--- Checking NISN in student report ---")
rekap = soup.find('div', {'id': 'siswaStep6'})
rekap_text = rekap.get_text()
assert '0068492019' not in rekap_text, "Dummy NISN found in rekap!"
assert 'NISN' not in rekap_text, "Word NISN found in rekap!"
print("PASS: Zero NISN in student rekap report!")

print("\n--- Checking Bullet characters • ---")
assert '•' not in backend_html, "Bullet • character still found!"
print("PASS: Zero bullet • characters remain!")

print("\n--- Checking Robot Icons fa-robot ---")
assert 'fa-robot' not in backend_html, "fa-robot still found!"
print("PASS: Zero fa-robot icons remain!")

print("\n>>> ALL CRITICAL VERIFICATIONS PASSED 100%! <<<")
