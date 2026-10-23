with open('backend/templates/index.html', 'r', encoding='utf-8') as f:
    content = f.read()

with open('career_planning_sman_3_jakarta.html', 'w', encoding='utf-8') as f:
    f.write(content)

print("Synchronized career_planning_sman_3_jakarta.html from backend/templates/index.html")
