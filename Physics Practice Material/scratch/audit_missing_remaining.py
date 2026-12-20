import json
import os

base_dir = r"f:\Physics Practice Material"
answers_path = os.path.join(base_dir, "scratch", "answers_remaining.json")
parsed_path = os.path.join(base_dir, "scratch", "structured_questions_remaining.json")

with open(answers_path, "r", encoding="utf-8") as f:
    answers = json.load(f)

with open(parsed_path, "r", encoding="utf-8") as f:
    parsed_all = json.load(f)

def canonical_key(k):
    return k.lower().replace("_", "-").replace(" ", "-")

answers_normalized = {canonical_key(x): y for x, y in answers.items()}

print("=== GAPS IN REMAINING CHAPTERS ===")
for k, q_list in sorted(parsed_all.items()):
    ans_data = answers_normalized.get(canonical_key(k), {})
    expected_nums = set(int(x) for x in ans_data.keys())
    parsed_nums = set(q["num"] for q in q_list)
    
    missing = sorted(list(expected_nums - parsed_nums))
    if missing:
        print(f"{k}: missing {len(missing)} questions: {missing}")
