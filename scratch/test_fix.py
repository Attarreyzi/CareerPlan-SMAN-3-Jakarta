with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Let's insert </div> after line 957
# In zero-based index, line 957 is index 956.
print("Line 957 was:", lines[956])

# Let's see what happens if we add </div>\n
new_lines = lines[:957] + ["        </div>\n"] + lines[957:]

test_html = "".join(new_lines)

from bs4 import BeautifulSoup
soup = BeautifulSoup(test_html, 'html.parser')

steps = ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']
for s_id in steps:
    el = soup.find('div', {'id': s_id})
    if el:
        parent = el.parent
        parent_id = parent.get('id', 'NO_ID')
        parent_class = " ".join(parent.get('class', []))
        print(f"{s_id}: Parent tag: <{parent.name} id='{parent_id}' class='{parent_class[:50]}'>")

# Also check view-siswa and view-bk
view_siswa = soup.find('section', {'id': 'view-siswa'})
view_bk = soup.find('section', {'id': 'view-bk'})
print("view-siswa parent:", view_siswa.parent.name if view_siswa else None)
print("view-bk parent:", view_bk.parent.name if view_bk else None)
