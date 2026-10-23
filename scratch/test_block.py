with open('career_planning_sman_3_jakarta.html', 'r', encoding='utf-8') as f:
    content = f.read()

start_marker = "    // Tanya Jawab Konselor BK Interaktif\n    function selectQAQuestion(qNum) {"
end_marker = "    // Profile Selection Helpers"

assert start_marker in content, "start_marker not found"
assert end_marker in content, "end_marker not found"

start_idx = content.find(start_marker)
end_idx = content.find(end_marker, start_idx)
old_qa_block = content[start_idx:end_idx]
print(f"Found old_qa_block ({len(old_qa_block)} chars):\n{old_qa_block[:100]}...\n...{old_qa_block[-100:]}")
