with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    lines = f.readlines()

# Let's track div opening and closing around line 498 to 1600
open_divs = []
for idx, line in enumerate(lines):
    line_num = idx + 1
    # Check if this line has id="siswaStep..."
    for step_id in ['siswaStep1', 'siswaStep2', 'siswaStep3', 'siswaStep4', 'siswaStep5', 'siswaStep6']:
        if f'id="{step_id}"' in line:
            print(f"L{line_num}: Found {step_id}, open div stack depth: {len(open_divs)}")
            print(f"  Parent div opened at: {open_divs[-1] if open_divs else 'None'}")
    
    # Simple tag tracker
    # Count <div and </div
    # (Rough count, accounting for multiple per line)
    import re
    opens = re.findall(r'<div\b', line)
    closes = re.findall(r'</div\b', line)
    
    for _ in opens:
        open_divs.append((line_num, line.strip()[:60]))
    for _ in closes:
        if open_divs:
            closed = open_divs.pop()
            if 'siswaStep' in closed[1]:
                print(f"L{line_num}: Closed {closed[1]} (opened at L{closed[0]})")
            elif closed[0] == 498:
                print(f"L{line_num}: Closed L498 (The STEP CONTENT WRAPPER!) - current depth: {len(open_divs)}")
