import os

dir_path = r"f:\Physics Practice Material\scratch\ocr_results"
words = ["figure", "fig", "diagram", "shown in"]

for file in os.listdir(dir_path):
    if file.endswith(".txt"):
        path = os.path.join(dir_path, file)
        print(f"=== {file} ===")
        with open(path, "r", encoding="utf-8") as f:
            for line_no, line in enumerate(f, 1):
                lower_line = line.lower()
                if any(w in lower_line for w in words):
                    print(f"  Line {line_no}: {line.strip()}")
        print()
