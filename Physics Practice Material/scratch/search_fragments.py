import os

dir_path = r"f:\Physics Practice Material\scratch\ocr_results"
fragments = [
    "angular momentum", "second orbit", "ratio of", "energy required", "excited state", "first Bohr"
]

with open(os.path.join(dir_path, "atomic_physics_01.txt"), "r", encoding="utf-8") as f:
    lines = f.readlines()

for frag in fragments:
    print(f"=== Searching for '{frag}' ===")
    for line_no, line in enumerate(lines, 1):
        if frag in line.lower():
            print(f"  Line {line_no}: {line.strip()}")
    print()
