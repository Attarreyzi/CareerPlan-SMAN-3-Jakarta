with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

import re

# Let's inspect between lines 835 and 960
for i in range(834, 960):
    line = lines[i]
    opens = re.findall(r'<div\b[^>]*>', line)
    closes = re.findall(r'</div>', line)
    if opens or closes:
        print(f"L{i+1}: +{len(opens)} -{len(closes)} | {line.strip()[:80]}")
