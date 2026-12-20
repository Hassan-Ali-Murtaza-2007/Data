import fitz
import os
import json

base_dir = r"f:\Physics Practice Material"
output_file = os.path.join(base_dir, "scratch", "answers_remaining.json")

# List of all remaining PDFs
subdirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d[0].isdigit()]
subdirs.sort(key=lambda x: int(x.split(".")[0]))
remaining_dirs = [d for d in subdirs if int(d.split(".")[0]) >= 8]

pdf_files = []
for d in remaining_dirs:
    dir_path = os.path.join(base_dir, d)
    files = [f for f in os.listdir(dir_path) if f.lower().endswith(".pdf")]
    for f in sorted(files):
        pdf_files.append((d, f))

def parse_ch6_table(data):
    # Column-pairs of [q_num, answer]
    answers = {}
    for row in data:
        if not row:
            continue
        # Clean up row items
        row = [str(x).strip() if x is not None else "" for x in row]
        if not row or any("answer" in x.lower() for x in row):
            continue
        for c in range(0, len(row), 2):
            if c+1 < len(row):
                q_str = row[c].strip()
                ans_str = row[c+1].strip()
                # Check if it looks like a question number and option (A-E)
                # Sometimes a dot is attached like "1."
                q_str_num = q_str.rstrip(".")
                if q_str_num.isdigit() and len(ans_str) == 1 and ans_str.upper() in "ABCDE":
                    answers[int(q_str_num)] = ans_str.upper()
    return answers

def parse_ch7_table(data):
    # Interleaved rows: row of q_nums, followed by row of answers
    answers = {}
    q_nums = []
    for row in data:
        if not row:
            continue
        row_cleaned = [str(x).strip() for x in row if x is not None]
        if not row_cleaned or any("answer" in x.lower() for x in row_cleaned):
            continue
        # Check if this row is question numbers (mostly digits)
        is_q_row = False
        nums_in_row = [x.rstrip(".") for x in row_cleaned if x.rstrip(".").isdigit()]
        if len(nums_in_row) > len(row_cleaned) * 0.4:  # if at least 40% are digits
            is_q_row = True
        
        if is_q_row:
            q_nums = [int(x.rstrip(".")) if x.rstrip(".").isdigit() else None for x in row_cleaned]
        else:
            if q_nums:
                for idx, ans in enumerate(row_cleaned):
                    if idx < len(q_nums) and q_nums[idx] is not None and len(ans) == 1 and ans.upper() in "ABCDE":
                        answers[q_nums[idx]] = ans.upper()
                q_nums = []
    return answers

results = {}

for d, f in pdf_files:
    pdf_path = os.path.join(base_dir, d, f)
    ch_id = d.split(".")[1].strip().lower().replace(" & ", "-").replace(" (kinematics)", "").replace(", ", "-").replace(" ", "-")
    sheet_num = f.split(".pdf")[0][-2:].strip()
    key = f"{ch_id}_{sheet_num}"
    
    print(f"=== Reading {d}/{f} ===")
    doc = fitz.open(pdf_path)
    
    # Try last page, if no tables, try second to last page
    ans = {}
    for p_idx in [-1, -2]:
        if abs(p_idx) > len(doc):
            continue
        page = doc[p_idx]
        tables = page.find_tables()
        if tables.tables:
            data = tables.tables[0].extract()
            # Try both parsing styles and see which one returns more answers
            ans_ch6 = parse_ch6_table(data)
            ans_ch7 = parse_ch7_table(data)
            if len(ans_ch6) > len(ans_ch7):
                ans = ans_ch6
                style = "column-pair"
            else:
                ans = ans_ch7
                style = "interleaved-row"
            
            if len(ans) > 0:
                print(f"  Parsed {len(ans)} answers from page {len(doc) + p_idx + 1} using {style} style.")
                break
    
    if not ans:
        print("  WARNING: Could not parse any answers for this PDF!")
    else:
        # Convert keys to strings for JSON
        results[key] = {str(k): v for k, v in ans.items()}
    
    doc.close()

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)
print("Saved answers to", output_file)
