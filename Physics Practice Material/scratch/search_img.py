import re

with open(r"f:\Physics Practice Material\Physics Practice.html", "r", encoding="utf-8") as f:
    content = f.read()

print("Images found:")
for src in re.findall(r'src=["\']([^"\']+)["\']', content):
    print("  " + src)
    
print("Images inside DATA:")
# search for anything like img: or image:
for img in re.findall(r'img\s*:\s*["\']([^"\']+)["\']', content):
    print("  " + img)
