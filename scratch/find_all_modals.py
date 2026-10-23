with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

import re
modals = re.findall(r'id="(modal[^"]+)"', content)
print("Modals found in file:", set(modals))
