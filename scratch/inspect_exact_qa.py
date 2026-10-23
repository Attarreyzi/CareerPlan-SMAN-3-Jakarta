with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(2500, len(lines)):
    if 'selectQAQuestion' in lines[i]:
        for k in range(max(0, i-2), min(i+25, len(lines))):
            print(f"L{k+1}: {repr(lines[k])}")
        break
