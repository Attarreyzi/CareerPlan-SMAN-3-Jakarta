with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    html = f.read()

from bs4 import BeautifulSoup

soup = BeautifulSoup(html, 'html.parser')

steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s_id in steps:
    el = soup.find('div', {'id': s_id})
    if el:
        parent = el.parent
        parent_id = parent.get('id', 'NO_ID')
        parent_class = " ".join(parent.get('class', []))
        print(f"{s_id} found! Parent tag: <{parent.name} id='{parent_id}' class='{parent_class[:50]}'>")
    else:
        print(f"ERROR: {s_id} NOT FOUND!")
