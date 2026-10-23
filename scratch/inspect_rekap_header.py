with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(1588, 1603):
    print(f"L{i+1}: {repr(lines[i])}")
