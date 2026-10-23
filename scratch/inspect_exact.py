with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(945, 965):
    print(f"L{i+1}: {repr(lines[i])}")
