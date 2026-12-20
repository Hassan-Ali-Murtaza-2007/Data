import fitz
import os
import json

base_dir = r"f:\Physics Practice Material"
output_file = os.path.join(base_dir, "scratch", "answers.json")

results = {}

def parse_ch6_table(data):
    # Column-pairs of [q_num, answer]
    answers = {}
    for row in data:
        if not row or row[0] == 'Answer Keys':
            continue
        for c in range(0, len(row), 2):
            if c+1 < len(row) and row[c] is not None:
                q_str = str(row[c]).strip()
                ans_str = str(row[c+1]).strip() if row[c+1] is not None else ""
                if q_str.isdigit():
                    answers[int(q_str)] = ans_str
    return answers

def parse_ch7_table(data):
    # Interleaved rows: row of q_nums, followed by row of answers
    answers = {}
    q_nums = []
    for row in data:
        if not row or row[0] == 'Answer Keys':
            continue
        # Check if this row is question numbers (mostly digits)
        is_q_row = False
        row_cleaned = [str(x).strip() for x in row if x is not None]
        if row_cleaned and all(x.isdigit() or x == '' for x in row_cleaned):
            is_q_row = True
        
        if is_q_row:
            q_nums = [int(x) if x.isdigit() else None for x in row_cleaned]
        else:
            if q_nums:
                for idx, ans in enumerate(row_cleaned):
                    if idx < len(q_nums) and q_nums[idx] is not None:
                        answers[q_nums[idx]] = ans
                q_nums = []
    return answers

# Chapter 6
ch6_pdfs = [
    ("atomic-physics", 1, r"6. Atomic Physics\Atomic Physics 01.pdf"),
    ("atomic-physics", 2, r"6. Atomic Physics\Atomic Physics 02.pdf"),
    ("atomic-physics", 3, r"6. Atomic Physics\Atomic Physics 03.pdf"),
]

for ch_id, sheet_num, rel_path in ch6_pdfs:
    path = os.path.join(base_dir, rel_path)
    doc = fitz.open(path)
    page = doc[-1]
    tables = page.find_tables()
    if tables.tables:
        data = tables.tables[0].extract()
        ans = parse_ch6_table(data)
        key = f"{ch_id}_{sheet_num}"
        results[key] = ans
        print(f"Parsed {rel_path}: {len(ans)} answers. Max question number: {max(ans.keys()) if ans else 0}")

# Chapter 7
ch7_pdfs = [
    ("nuclear-physics", 1, r"7. Nuclear Physics\Nuclear Physics 01.pdf"),
    ("nuclear-physics", 2, r"7. Nuclear Physics\Nuclear Physics 02.pdf"),
    ("nuclear-physics", 3, r"7. Nuclear Physics\Nuclear Physics 03.pdf"),
    ("nuclear-physics", 4, r"7. Nuclear Physics\Nuclear Physics 04.pdf"),
]

for ch_id, sheet_num, rel_path in ch7_pdfs:
    path = os.path.join(base_dir, rel_path)
    doc = fitz.open(path)
    page = doc[-1]
    tables = page.find_tables()
    if tables.tables:
        data = tables.tables[0].extract()
        ans = parse_ch7_table(data)
        key = f"{ch_id}_{sheet_num}"
        results[key] = ans
        print(f"Parsed {rel_path}: {len(ans)} answers. Max question number: {max(ans.keys()) if ans else 0}")

with open(output_file, "w", encoding="utf-8") as f:
    json.dump(results, f, indent=2)
print("Saved answers to", output_file)
