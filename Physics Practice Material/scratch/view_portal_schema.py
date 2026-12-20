with open(r"f:\Physics Practice Material\Physics Practice.html", "r", encoding="utf-8") as f:
    lines = f.readlines()

out_path = r"f:\Physics Practice Material\scratch\portal_schema_output.txt"
with open(out_path, "w", encoding="utf-8") as out:
    for idx, line in enumerate(lines):
        if "const DATA" in line or "var DATA" in line:
            out.write(f"DATA starts at line {idx+1}\n")
            for l in lines[idx:idx+40]:
                out.write(f"  {l.rstrip()}\n")
        if "item.img" in line:
            out.write(f"item.img at line {idx+1}\n")
            # print 10 lines around it
            start = max(0, idx - 5)
            end = min(len(lines), idx + 10)
            for i in range(start, end):
                out.write(f"  {i+1}: {lines[i].rstrip()}\n")
print("Saved to", out_path)
