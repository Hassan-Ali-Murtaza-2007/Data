import re
import json
import os

base_dir = r"f:\Physics Practice Material"
ocr_dir = os.path.join(base_dir, "scratch", "ocr_results")
answers_path = os.path.join(base_dir, "scratch", "answers_remaining.json")

def clean_text(text):
    text = text.strip()
    text = re.sub(r"^cS\b", "", text)
    text = re.sub(r"^CamScanner\b", "", text)
    return text.strip()

def canonical_key(k):
    return k.lower().replace("_", "-").replace(" ", "-")

def robust_parse(file_path, key, answers):
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    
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
    
    # Normalize numbering anomalies
    normalized_lines = []
    for line in lines:
        line_clean = line
        line_clean = re.sub(r"^\.\s*(\d+)", r"\1", line_clean)
        line_clean = re.sub(r"^1o\.", "10.", line_clean)
        line_clean = re.sub(r"^2o\.", "20.", line_clean)
        line_clean = re.sub(r"^3o\.", "30.", line_clean)
        line_clean = re.sub(r"^4o\.", "40.", line_clean)
        line_clean = re.sub(r"^5o\.", "50.", line_clean)
        line_clean = re.sub(r"^6o\.", "60.", line_clean)
        line_clean = re.sub(r"^7o\.", "70.", line_clean)
        line_clean = re.sub(r"^8o\.", "80.", line_clean)
        line_clean = re.sub(r"^9o\.", "90.", line_clean)
        line_clean = re.sub(r"^10o\.", "100.", line_clean)
        line_clean = re.sub(r"^11o\.", "110.", line_clean)
        line_clean = re.sub(r"^12o\.", "120.", line_clean)
        line_clean = re.sub(r"^13o\.", "130.", line_clean)
        line_clean = re.sub(r"^14o\.", "140.", line_clean)
        line_clean = re.sub(r"^15o\.", "150.", line_clean)
        line_clean = re.sub(r"^16o\.", "160.", line_clean)
        line_clean = re.sub(r"^17o\.", "170.", line_clean)
        line_clean = re.sub(r"^18o\.", "180.", line_clean)
        line_clean = re.sub(r"^19o\.", "190.", line_clean)
        line_clean = re.sub(r"^20o\.", "200.", line_clean)
        
        # New normalization for parenthesized numbers: e.g. "(50)" -> "50."
        line_clean = re.sub(r"^\((\d+)\)\s*", r"\1. ", line_clean)
        
        # New normalization for parenthesized options: e.g. "(a)" or "(A)" or "a." or "A." -> "A."
        line_clean = re.sub(r"^\(([a-eA-E])\)\s*", lambda m: m.group(1).upper() + ". ", line_clean)
        line_clean = re.sub(r"^([a-e])\.\s*", lambda m: m.group(1).upper() + ". ", line_clean)
        
        normalized_lines.append(line_clean)
        
    current_q = None
    q_re = re.compile(r"^(\d+)\s*\.\s*(.*)")
    opt_re = re.compile(r"^([A-E])\s*\.\s*(.*)")
    
    # Key mapping lookup (supports underscores and dashes)
    answers_normalized = {canonical_key(x): y for x, y in answers.items()}
    ans_data = answers_normalized.get(canonical_key(key), {})
    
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
                "a": ans_data.get(str(q_num), "")
            }
            i += 1
            while i < len(normalized_lines):
                nl = normalized_lines[i]
                if q_re.match(nl) or opt_re.match(nl) or "ANSWER KEY" in nl.upper() or "EXPLANATORY" in nl.upper():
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
            while i < len(normalized_lines):
                nl = normalized_lines[i]
                if q_re.match(nl) or opt_re.match(nl) or "ANSWER KEY" in nl.upper() or "EXPLANATORY" in nl.upper():
                    break
                opt_text += " " + nl
                i += 1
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
    seen = set()
    for q in questions:
        if q["num"] >= 1 and q["num"] <= len(ans_data) and q["num"] not in seen:
            clean_qs.append(q)
            seen.add(q["num"])
            
    clean_qs.sort(key=lambda x: x["num"])
    return clean_qs

def main():
    if not os.path.exists(answers_path):
        print("Answers JSON not found. Running parse_answers_from_ocr first is necessary.")
        return

    with open(answers_path, "r", encoding="utf-8") as f:
        answers = json.load(f)
        
    answers_normalized = {canonical_key(x): y for x, y in answers.items()}
    parsed_all = {}
    txt_files = sorted([f for f in os.listdir(ocr_dir) if f.endswith(".txt")])
    
    for f in txt_files:
        if f in ["atomic_physics_01.txt", "atomic_physics_02.txt", "atomic_physics_03.txt",
                 "nuclear_physics_01.txt", "nuclear_physics_02.txt", "nuclear_physics_03.txt", "nuclear_physics_04.txt"]:
            continue
            
        k = f.replace(".txt", "")
        path = os.path.join(ocr_dir, f)
        parsed = robust_parse(path, k, answers)
        parsed_all[k] = parsed
        
        # Get matching answer dict
        ans_data = answers_normalized.get(canonical_key(k), {})
        expected = len(ans_data)
        print(f"Parsed {k}: {len(parsed)} / {expected} questions.")
        
    out_json = os.path.join(base_dir, "scratch", "structured_questions_remaining.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(parsed_all, f, indent=2, ensure_ascii=False)
    print("Saved structured questions to", out_json)

if __name__ == "__main__":
    main()
