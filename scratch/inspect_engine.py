with open('backend/recommendations/engine.py', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print(f"Total lines in engine.py: {len(lines)}")
for i in range(min(80, len(lines))):
    print(lines[i], end="")
