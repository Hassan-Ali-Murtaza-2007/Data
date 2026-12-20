import os

base_dir = r"f:\Physics Practice Material"
subdirs = [d for d in os.listdir(base_dir) if os.path.isdir(os.path.join(base_dir, d)) and d[0].isdigit()]
# Sort them by number
subdirs.sort(key=lambda x: int(x.split(".")[0]))

for d in subdirs:
    dir_path = os.path.join(base_dir, d)
    files = os.listdir(dir_path)
    print(f"=== {d} ({len(files)} files) ===")
    for f in sorted(files)[:10]:
        f_path = os.path.join(dir_path, f)
        size = os.path.getsize(f_path) if os.path.isfile(f_path) else "dir"
        print(f"  {f} ({size} bytes)")
    if len(files) > 10:
        print("  ...")
    print()
