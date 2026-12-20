import json

with open(r"f:\Physics Practice Material\Physics Practice.html", "r", encoding="utf-8") as f:
    content = f.read()

idx = content.find("const DATA=")
end_idx = content.find("</script>", idx)
json_str = content[idx+11:end_idx].strip().rstrip(";")
data = json.loads(json_str)

for ch in data["chapters"]:
    print(f"Chapter {ch['no']}: {ch['name']} ({ch['id']}) - {len(ch['sheets'])} sheets")
    for sh in ch["sheets"]:
        print(f"  Sheet {sh['n']}: {sh['title']} ({len(sh['questions'])} questions)")
