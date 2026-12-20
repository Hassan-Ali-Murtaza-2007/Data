import json
import re
import os

base_dir = r"f:\Physics Practice Material"
html_path = os.path.join(base_dir, "Physics Practice.html")

# Load integrated questions
with open(os.path.join(base_dir, "scratch", "final_chapters_data.json"), "r", encoding="utf-8") as f:
    questions_data = json.load(f)

# Read HTML file
with open(html_path, "r", encoding="utf-8") as f:
    html_content = f.read()

# Locate DATA object
idx = html_content.find("const DATA=")
if idx == -1:
    raise ValueError("Could not find const DATA= in HTML portal!")

end_idx = html_content.find("</script>", idx)
if end_idx == -1:
    raise ValueError("Could not find </script> after const DATA=!")

# Extract current JSON string
json_str = html_content[idx + 11:end_idx].strip()
if json_str.endswith(";"):
    json_str = json_str[:-1]

data = json.loads(json_str)

# Define sheet structures
atomic_sheets = [
    {
        "n": 1,
        "title": "Bohr's Theory & Results",
        "topic": "Bohr postulates, orbital radius, velocity, electron energy levels, and Rydberg constant calculations",
        "questions": questions_data["atomic-physics_1"]
    },
    {
        "n": 2,
        "title": "Hydrogen Spectrum",
        "topic": "Lyman, Balmer, Paschen, Brackett, and Pfund series transitions and wavelengths",
        "questions": questions_data["atomic-physics_2"]
    },
    {
        "n": 3,
        "title": "X-Rays & Inner Shell Transitions",
        "topic": "Production of X-rays, continuous and characteristic spectra, Moseley's law, and CAT scans",
        "questions": questions_data["atomic-physics_3"]
    }
]

nuclear_sheets = [
    {
        "n": 1,
        "title": "Basic Concepts",
        "topic": "Properties of nucleus, nuclear forces, isotopes/isobars/isotones, and introduction to radioactivity",
        "questions": questions_data["nuclear-physics_1"]
    },
    {
        "n": 2,
        "title": "Radioactive Emissions",
        "topic": "Alpha, beta, and gamma decay processes, properties of radiations, and nuclear transmutation reactions",
        "questions": questions_data["nuclear-physics_2"]
    },
    {
        "n": 3,
        "title": "Law of Radioactive Decay & Half-Life",
        "topic": "Decay law, decay constant, half-life, mean life, and activity calculations",
        "questions": questions_data["nuclear-physics_3"]
    },
    {
        "n": 4,
        "title": "Mass Defect & Binding Energy",
        "topic": "Mass defect, binding energy calculations, binding energy per nucleon curve, and nuclear stability",
        "questions": questions_data["nuclear-physics_4"]
    }
]

# Update the chapters in DATA
updated_atomic = False
updated_nuclear = False

for chapter in data["chapters"]:
    if chapter["id"] == "atomic-physics":
        chapter["sheets"] = atomic_sheets
        updated_atomic = True
        print("Updated Chapter 6 (Atomic Physics) sheets.")
    elif chapter["id"] == "nuclear-physics":
        chapter["sheets"] = nuclear_sheets
        updated_nuclear = True
        print("Updated Chapter 7 (Nuclear Physics) sheets.")

if not (updated_atomic and updated_nuclear):
    raise ValueError("Did not find both atomic-physics and nuclear-physics chapters in DATA!")

# Serialize updated DATA
# Ensure ASCII is false to preserve Greek letters and unicode symbols in the JSON output!
new_json_str = json.dumps(data, ensure_ascii=False)

# Reconstruct HTML content
new_html_content = html_content[:idx + 11] + new_json_str + ";" + html_content[end_idx:]

# Backup existing file before overwrite
backup_path = html_path + ".bak"
with open(backup_path, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"Backup saved to {backup_path}")

# Write to the main file
with open(html_path, "w", encoding="utf-8") as f:
    f.write(new_html_content)
print("Successfully merged and saved updated portal!")
