with open(r"f:\Physics Practice Material\Physics Practice.html", "r", encoding="utf-8") as f:
    content = f.read()

import re
matches = []
for idx, line in enumerate(content.split("\n")):
    if "fig" in line or "img" in line:
        matches.append(f"{idx+1}: {line.strip()}")

with open(r"f:\Physics Practice Material\scratch\fig_usage.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(matches))

print("Saved fig/img usage to scratch/fig_usage.txt")
