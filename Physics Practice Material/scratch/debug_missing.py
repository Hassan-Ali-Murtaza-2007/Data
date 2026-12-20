import re

def debug_file(txt_path, missing_nums, out_f):
    out_f.write(f"=== Debugging {txt_path} ===\n")
    with open(txt_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    
    for num in missing_nums:
        out_f.write(f"--- Missing Q{num} ---\n")
        found = False
        for idx, line in enumerate(lines):
            match = re.match(r"^" + str(num) + r"\b", line.strip())
            if match or (str(num) in line and len(line.strip()) < 50):
                start = max(0, idx - 4)
                end = min(len(lines), idx + 8)
                out_f.write(f"Context (lines {start+1} to {end}):\n")
                for j in range(start, end):
                    out_f.write(f"  {j+1}: {lines[j].strip()}\n")
                found = True
                break
        if not found:
            prev_num = num - 1
            next_num = num + 1
            out_f.write(f"Could not find Q{num} by number. Searching between Q{prev_num} and Q{next_num}...\n")
            prev_idx = -1
            next_idx = -1
            for idx, line in enumerate(lines):
                if re.match(r"^" + str(prev_num) + r"\b", line.strip()):
                    prev_idx = idx
                if re.match(r"^" + str(next_num) + r"\b", line.strip()):
                    next_idx = idx
                    break
            if prev_idx != -1 and next_idx != -1:
                out_f.write(f"Context between Q{prev_num} and Q{next_num} (lines {prev_idx+1} to {next_idx+1}):\n")
                for j in range(prev_idx, next_idx + 1):
                    out_f.write(f"  {j+1}: {lines[j].strip()}\n")
            elif prev_idx != -1:
                out_f.write(f"Context after Q{prev_num} (lines {prev_idx+1} to {prev_idx+15}):\n")
                for j in range(prev_idx, min(len(lines), prev_idx + 15)):
                    out_f.write(f"  {j+1}: {lines[j].strip()}\n")
    out_f.write("\n")

out_path = r"f:\Physics Practice Material\scratch\debug_missing.txt"
with open(out_path, "w", encoding="utf-8") as out_f:
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_01.txt", [2, 4, 12, 25, 39, 50, 52, 57, 71], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_02.txt", [1, 2, 10, 27, 28, 29, 40, 41, 42, 51, 60, 78], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\atomic_physics_03.txt", [38], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_01.txt", [10, 50, 60], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_02.txt", [2, 3, 36, 46, 47, 54, 60, 61], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_03.txt", [1, 20, 22, 24, 40], out_f)
    debug_file(r"f:\Physics Practice Material\scratch\ocr_results\nuclear_physics_04.txt", [15], out_f)

print("Saved debug to", out_path)
