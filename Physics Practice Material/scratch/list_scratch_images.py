import os

images_dir = r"f:\Physics Practice Material\scratch\images"
if os.path.exists(images_dir):
    files = os.listdir(images_dir)
    print(f"Total files in scratch/images: {len(files)}")
    prefixes = set()
    for f in files:
        # find prefix (e.g. atomic_physics_01)
        m = f.split("_page")[0]
        prefixes.add(m)
    print("Prefixes found in images:")
    for p in sorted(list(prefixes)):
        print(f"  {p}")
else:
    print("Images directory does not exist.")
