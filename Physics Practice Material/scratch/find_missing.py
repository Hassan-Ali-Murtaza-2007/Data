import json

with open(r"f:\Physics Practice Material\scratch\answers.json", "r", encoding="utf-8") as f:
    answers = json.load(f)

with open(r"f:\Physics Practice Material\scratch\structured_questions.json", "r", encoding="utf-8") as f:
    structured = json.load(f)

for key, qs in structured.items():
    ans_dict = answers.get(key, {})
    total_answers = len(ans_dict)
    max_num = max(int(k) for k in ans_dict.keys()) if ans_dict else 0
    
    parsed_nums = set(q["num"] for q in qs)
    all_nums = set(range(1, max_num + 1))
    missing = all_nums - parsed_nums
    
    print(f"=== {key} ===")
    print(f"  Parsed {len(parsed_nums)} / {max_num} questions")
    if missing:
        print(f"  Missing question numbers: {sorted(list(missing))}")
    else:
        print("  None missing!")
    print()
