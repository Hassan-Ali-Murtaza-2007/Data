import os
import re
import json

base_dir = r"f:\Physics Practice Material"
ocr_dir = os.path.join(base_dir, "scratch", "ocr_results")
output_file = os.path.join(base_dir, "scratch", "answers_remaining.json")

# Load existing answers from JSON if they exist, to merge
if os.path.exists(output_file):
    with open(output_file, "r", encoding="utf-8") as f:
        all_answers = json.load(f)
else:
    all_answers = {}

# List all txt files
txt_files = [f for f in os.listdir(ocr_dir) if f.endswith(".txt")]

def parse_last_page_answers(txt_path):
    with open(txt_path, "r", encoding="utf-8") as f:
        content = f.read()
        
    pages = content.split("=== PAGE ")
    if len(pages) < 2:
        return {}
        
    # Grab last page
    last_page = pages[-1].strip()
    
    # Let's search for question-answer pairs
    answers = {}
    
    # Pattern 1: Grid like "1. A 2. B 3. C" or "1 A 2 B" or "1: A" or "1-A"
    # Matches: number followed by option A, B, C, D, E
    # Options can be uppercase or lowercase, possibly separated by dot, dash, colon, spaces
    matches = re.findall(r"\b(\d+)\s*[\.\-\:\s]*\s*([A-Ea-e])\b", last_page)
    
    # Validate matches: we expect a sequence of numbers starting around 1 and increasing
    # Filter matches where the number makes sense
    candidate_ans = {}
    for num_str, letter in matches:
        num = int(num_str)
        letter = letter.upper()
        # Keep candidate if number is reasonable (e.g. <= 300)
        if num < 300:
            candidate_ans[num] = letter
            
    if len(candidate_ans) > 5:
        # Check if the keys cover a sequential range of questions (e.g., at least 50% density)
        max_num = max(candidate_ans.keys())
        density = len(candidate_ans) / max_num if max_num > 0 else 0
        if density > 0.4:
            return candidate_ans
            
    # Pattern 2: Interleaved rows (like Chapter 7)
    # e.g.,
    # 1 2 3 4 5 6
    # A B C D A B
    # Let's extract all tokens from the last page
    lines = [line.strip() for line in last_page.split("\n") if line.strip()]
    
    for idx, line in enumerate(lines):
        tokens = line.split()
        # Check if this row is all question numbers
        if tokens and all(t.rstrip(".").isdigit() for t in tokens):
            # Check next row for answers
            if idx + 1 < len(lines):
                next_tokens = lines[idx+1].split()
                if len(next_tokens) == len(tokens) and all(len(t) == 1 and t.upper() in "ABCDE" for t in next_tokens):
                    for q, a in zip(tokens, next_tokens):
                        answers[int(q.rstrip("."))] = a.upper()
                        
    if len(answers) > 5:
        return answers
        
    # Pattern 3: Fallback loose match
    # Just search for any digits and single letters in the text
    # sometimes there are words, so let's only take lines that have mostly Q-A pairs
    # e.g. "1. B", "12. C"
    loose_matches = re.findall(r"\b(\d+)\s*[\.\,\-\s]\s*([A-E])\b", last_page)
    for q, a in loose_matches:
        answers[int(q)] = a.upper()
        
    return answers

print("Parsing answers from OCR text...")
for f in sorted(txt_files):
    if f in ["atomic_physics_01.txt", "atomic_physics_02.txt", "atomic_physics_03.txt",
             "nuclear_physics_01.txt", "nuclear_physics_02.txt", "nuclear_physics_03.txt", "nuclear_physics_04.txt"]:
        continue
        
    key = f.replace(".txt", "")
    txt_path = os.path.join(ocr_dir, f)
    ans = parse_last_page_answers(txt_path)
    
    if ans:
        # Convert keys to strings
        ans_str_keys = {str(k): v for k, v in ans.items()}
        # If we already have parsed answers from PDF tables, keep the one with more answers
        if key in all_answers and len(all_answers[key]) >= len(ans_str_keys):
            print(f"  {key}: keeping existing PDF-table parsed answers ({len(all_answers[key])})")
        else:
            all_answers[key] = ans_str_keys
            print(f"  {key}: parsed {len(ans_str_keys)} answers from OCR (max: {max(ans.keys())})")
    else:
        print(f"  {key}: WARNING - Could not find answers on last page of OCR!")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(all_answers, f, indent=2)
print("Updated answers saved to", output_file)
