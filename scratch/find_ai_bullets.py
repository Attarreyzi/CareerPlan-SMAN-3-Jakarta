with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

print("--- Lines with • or &bull; ---")
for i, l in enumerate(lines):
    if '•' in l or '&bull;' in l:
        print(f"L{i+1}: {l.strip()[:100]}")

print("\n--- Lines with fa-robot or ' AI' ---")
for i, l in enumerate(lines):
    if 'fa-robot' in l or ' AI ' in l or ' AI<' in l or ' AI)' in l:
        print(f"L{i+1}: {l.strip()[:100]}")
