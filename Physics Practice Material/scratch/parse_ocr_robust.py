import re
import json
import os

base_dir = r"f:\Physics Practice Material"
ocr_dir = os.path.join(base_dir, "scratch", "ocr_results")

# Load answers
with open(os.path.join(base_dir, "scratch", "answers.json"), "r", encoding="utf-8") as f:
    answers = json.load(f)

def clean_text(text):
    text = text.strip()
    # clean some watermarks or headers
    text = re.sub(r"^cS\b", "", text)
    text = re.sub(r"^CamScanner\b", "", text)
    return text.strip()

def robust_parse(file_path, key):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
    # Split content by pages
    pages = content.split("=== PAGE ")
    lines = []
    for page in pages:
        if not page.strip():
            continue
        page_lines = page.split("\n")[1:] # skip number line
        for l in page_lines:
            cleaned = clean_text(l)
            if cleaned:
                lines.append(cleaned)
                
    questions = []
    
    # Let's search for lines indicating a new question.
    # A line indicates a question if it starts with something like:
    # "1.", "12.", "1o.", "5o.", ". 71.", "r." (if followed by capital letters or typical question stems)
    # Let's normalize question number indicators at the start of lines:
    normalized_lines = []
    q_start_pattern = re.compile(r"^(\.?\s*\d+[\s\.\,\_\-]*o?|\br\b|\b\d+o\b)\s*\.\s*(.*)")
    
    # Map of manually identified corrupted numbers in OCR
    # (e.g. "5o" -> "50", "r." -> "52.")
    # We can detect them contextually if they are followed by question text.
    
    for line in lines:
        # Check if line looks like a question start
        # e.g., starts with a dot then number, or number then letter 'o' instead of '0', or just numbers
        line_clean = line
        
        # Replace '. 71.' with '71.'
        line_clean = re.sub(r"^\.\s*(\d+)", r"\1", line_clean)
        # Replace '5o.' with '50.'
        line_clean = re.sub(r"^5o\.", "50.", line_clean)
        # Replace '6o.' with '60.'
        line_clean = re.sub(r"^6o\.", "60.", line_clean)
        # Replace '7o.' with '70.'
        line_clean = re.sub(r"^7o\.", "70.", line_clean)
        # Replace '1o.' with '10.'
        line_clean = re.sub(r"^1o\.", "10.", line_clean)
        # Replace '2o.' with '20.'
        line_clean = re.sub(r"^2o\.", "20.", line_clean)
        # Replace '3o.' with '30.'
        line_clean = re.sub(r"^3o\.", "30.", line_clean)
        # Replace '4o.' with '40.'
        line_clean = re.sub(r"^4o\.", "40.", line_clean)
        
        # Specific fixes for atomic_physics_01
        if key == "atomic-physics_1":
            if line_clean.startswith("r.The coulomb force"):
                line_clean = "52. The coulomb force" + line_clean[19:]
                
        normalized_lines.append(line_clean)
        
    current_q = None
    q_re = re.compile(r"^(\d+)\s*\.\s*(.*)")
    opt_re = re.compile(r"^([A-D])\s*\.\s*(.*)")
    
    i = 0
    while i < len(normalized_lines):
        line = normalized_lines[i]
        
        # Match question start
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
                "a": answers.get(key, {}).get(str(q_num), "")
            }
            i += 1
            # Consume until next question or option
            while i < len(normalized_lines):
                nl = normalized_lines[i]
                if q_re.match(nl) or opt_re.match(nl) or "Answer Keys" in nl:
                    break
                current_q["q"] += " " + nl
                i += 1
            continue
            
        # Match option
        opt_match = opt_re.match(line)
        if opt_match and current_q:
            opt_let = opt_match.group(1)
            opt_text = opt_match.group(2)
            i += 1
            # Consume until next option or question
            while i < len(normalized_lines):
                nl = normalized_lines[i]
                if q_re.match(nl) or opt_re.match(nl) or "Answer Keys" in nl:
                    break
                opt_text += " " + nl
                i += 1
            # Ensure correct option order or append
            current_q["o"].append(opt_text)
            continue
            
        # Stray line
        if current_q:
            if not current_q["o"]:
                current_q["q"] += " " + line
            else:
                current_q["o"][-1] += " " + line
        i += 1
        
    if current_q:
        questions.append(current_q)
        
    # Remove duplicates or keys that are lists of answers
    clean_qs = []
    for q in questions:
        if q["num"] <= len(answers.get(key, {})):
            clean_qs.append(q)
            
    # Sort by num
    clean_qs.sort(key=lambda x: x["num"])
    
    return clean_qs

# Run robust parse and print status
parsed_all = {}
files_to_parse = [
    ("atomic-physics", 1, "atomic_physics_01.txt"),
    ("atomic-physics", 2, "atomic_physics_02.txt"),
    ("atomic-physics", 3, "atomic_physics_03.txt"),
    ("nuclear-physics", 1, "nuclear_physics_01.txt"),
    ("nuclear-physics", 2, "nuclear_physics_02.txt"),
    ("nuclear-physics", 3, "nuclear_physics_03.txt"),
    ("nuclear-physics", 4, "nuclear_physics_04.txt"),
]

for ch_id, sheet_num, filename in files_to_parse:
    k = f"{ch_id}_{sheet_num}"
    path = os.path.join(ocr_dir, filename)
    parsed = robust_parse(path, k)
    parsed_all[k] = parsed
    print(f"Parsed {k}: {len(parsed)} questions. Max expected: {len(answers.get(k, {}))}")

with open(os.path.join(base_dir, "scratch", "structured_questions_robust.json"), "w", encoding="utf-8") as f:
    json.dump(parsed_all, f, indent=2, ensure_ascii=False)
