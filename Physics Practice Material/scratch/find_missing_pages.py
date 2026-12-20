import json
import re

with open(r"f:\Physics Practice Material\scratch\answers.json", "r", encoding="utf-8") as f:
    answers = json.load(f)

with open(r"f:\Physics Practice Material\scratch\structured_questions_robust.json", "r", encoding="utf-8") as f:
    structured = json.load(f)

files_to_check = [
    ("atomic-physics_1", r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_01.txt", "atomic_physics_01"),
    ("atomic-physics_2", r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_02.txt", "atomic_physics_02"),
    ("atomic-physics_3", r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_03.txt", "atomic_physics_03"),
    ("nuclear-physics_1", r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_01.txt", "nuclear_physics_01"),
    ("nuclear-physics_2", r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_02.txt", "nuclear_physics_02"),
    ("nuclear-physics_3", r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_03.txt", "nuclear_physics_03"),
    ("nuclear-physics_4", r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_04.txt", "nuclear_physics_04"),
]

with open(r"f:\Physics Practice Material\scratch\missing_report.txt", "w", encoding="utf-8") as out:
    for key, path, img_prefix in files_to_check:
        ans_dict = answers.get(key, {})
        max_num = max(int(k) for k in ans_dict.keys()) if ans_dict else 0
        qs = structured.get(key, [])
        parsed_nums = set(q["num"] for q in qs)
        all_nums = set(range(1, max_num + 1))
        missing = all_nums - parsed_nums
        
        out.write(f"=== {key} ===\n")
        out.write(f"Parsed {len(parsed_nums)} / {max_num} questions\n")
        out.write(f"Missing: {sorted(list(missing))}\n")
        
        with open(path, "r", encoding="utf-8") as f:
            lines = f.readlines()
            
        current_page = 0
        q_to_page = {}
        q_re = re.compile(r"^(\d+)\s*\.")
        
        for line in lines:
            line = line.strip()
            if line.startswith("=== PAGE"):
                m = re.search(r"PAGE (\d+)", line)
                if m:
                    current_page = int(m.group(1))
                continue
            m_q = q_re.match(line)
            if m_q:
                q_to_page[int(m_q.group(1))] = current_page
                
        for m in sorted(list(missing)):
            before = [q for q in q_to_page.keys() if q < m]
            after = [q for q in q_to_page.keys() if q > m]
            
            p_before = q_to_page[max(before)] if before else 1
            p_after = q_to_page[min(after)] if after else current_page
            
            out.write(f"  Q{m}: image is {img_prefix}_page{p_before}.png to {img_prefix}_page{p_after}.png\n")
            
            # Print raw lines in that page range
            out.write("  Raw lines around it:\n")
            for page_num in range(p_before, p_after + 1):
                out.write(f"    --- Page {page_num} ---\n")
                content = "".join(lines)
                parts = content.split(f"=== PAGE {page_num} ===")
                if len(parts) > 1:
                    page_content = parts[1].split("=== PAGE")[0].strip()
                    # print lines around where Q{m-1} or Q{m+1} would be
                    page_lines = page_content.split("\n")
                    for pl in page_lines:
                        pl_c = pl.strip()
                        if pl_c:
                            out.write(f"      {pl_c}\n")
        out.write("\n")

print("Saved report to f:\\Physics Practice Material\\scratch\\missing_report.txt")
