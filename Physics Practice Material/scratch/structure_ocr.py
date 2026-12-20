import re
import json
import os
import sys

def parse_ocr_file(txt_path, answers_dict):
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
        
    questions = []
    current_q = None
    
    q_re = re.compile(r"^(\d+)\s*\.\s*(.*)")
    opt_re = re.compile(r"^([A-D])\s*\.\s*(.*)")
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line or line.startswith("=== PAGE") or "CamScanner" in line:
            i += 1
            continue
            
        q_match = q_re.match(line)
        if q_match:
            if current_q:
                questions.append(current_q)
            q_num = int(q_match.group(1))
            q_text = q_match.group(2)
            current_q = {
                "num": q_num,
                "q": q_text,
                "o": [],
                "a": answers_dict.get(str(q_num), "")
            }
            i += 1
            while i < len(lines):
                next_line = lines[i].strip()
                if q_re.match(next_line) or opt_re.match(next_line) or next_line.startswith("=== PAGE"):
                    break
                if next_line and "CamScanner" not in next_line:
                    current_q["q"] += " " + next_line
                i += 1
            continue
            
        opt_match = opt_re.match(line)
        if opt_match and current_q:
            opt_letter = opt_match.group(1)
            opt_text = opt_match.group(2)
            i += 1
            while i < len(lines):
                next_line = lines[i].strip()
                if q_re.match(next_line) or opt_re.match(next_line) or next_line.startswith("=== PAGE"):
                    break
                if next_line and "CamScanner" not in next_line:
                    opt_text += " " + next_line
                i += 1
            current_q["o"].append(opt_text)
            continue
            
        if current_q:
            if not current_q["o"]:
                current_q["q"] += " " + line
            else:
                current_q["o"][-1] += " " + line
        i += 1
        
    if current_q:
        questions.append(current_q)
        
    return questions

# Load answers
with open(r"f:\Physics Practice Material\scratch\answers.json", "r", encoding="utf-8") as f:
    answers = json.load(f)

# Parse all files
files_to_parse = [
    ("atomic-physics", 1, r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_01.txt"),
    ("atomic-physics", 2, r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_02.txt"),
    ("atomic-physics", 3, r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_03.txt"),
    ("nuclear-physics", 1, r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_01.txt"),
    ("nuclear-physics", 2, r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_02.txt"),
    ("nuclear-physics", 3, r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_03.txt"),
    ("nuclear-physics", 4, r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_04.txt"),
]

output_data = {}
for ch_id, sheet_num, path in files_to_parse:
    key = f"{ch_id}_{sheet_num}"
    ch_answers = answers.get(key, {})
    parsed = parse_ocr_file(path, ch_answers)
    output_data[key] = parsed
    print(f"Parsed {key}: {len(parsed)} questions")

out_path = r"f:\Physics Practice Material\scratch\structured_questions.json"
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(output_data, f, indent=2, ensure_ascii=False)
print("Saved structured questions to", out_path)
