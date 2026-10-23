with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'fa-robot' in l:
        print(f"L{i+1}: {l.strip()[:80]}")
