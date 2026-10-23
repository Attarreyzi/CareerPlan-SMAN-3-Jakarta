with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    backend_html = f.read()

with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    root_html = f.read()

assert backend_html == root_html, "Files are not identical!"
print(f"Files are 100% identical ({len(backend_html)} bytes)")

from bs4 import BeautifulSoup
soup = BeautifulSoup(backend_html, 'html.parser')

steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s in steps:
    el = soup.find('div', {'id': s})
    p = el.parent
    p_id = p.get('id', 'NO_ID')
    print(f"Step {s}: parent is <{p.name} id='{p_id}' class='{' '.join(p.get('class', []))[:35]}'>")
