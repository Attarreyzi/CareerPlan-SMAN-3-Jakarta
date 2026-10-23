with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    html = f.read()

import re

# Count in original
opens = len(re.findall(r'<div\b[^>]*>', html))
closes = len(re.findall(r'</div>', html))
print(f"Original: <div count={opens}, </div count={closes}, diff={opens - closes}")

# With fix
new_html = html.replace('<!-- ========================================================\n        <!-- SUB-STEP 3: Tahap 2 - Kuesioner Minat & Bakat Kejuruan', '</div>\n\n        <!-- ========================================================\n        <!-- SUB-STEP 3: Tahap 2 - Kuesioner Minat & Bakat Kejuruan')
# Wait, let's look at exact context around line 957
