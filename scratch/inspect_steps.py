with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(1730, min(1755, len(lines))):
    print(f"L{i+1}: {lines[i]}", end="")
