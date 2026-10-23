with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    b_lines = f.readlines()

with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    r_lines = f.readlines()

import difflib
diff = list(difflib.unified_diff(b_lines, r_lines, fromfile='backend/index.html', tofile='career_planning_sman_3_jakarta.html', n=2))
print(f"Total diff lines: {len(diff)}")
for line in diff[:30]:
    print(line, end="")
