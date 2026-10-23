with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i, l in enumerate(lines):
    if 'function selectQAQuestion' in l:
        for k in range(i, min(i+45, len(lines))):
            print(f"L{k+1}: {lines[k]}", end="")
        break
