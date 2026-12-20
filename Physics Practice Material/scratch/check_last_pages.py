import fitz
import os

base_dir = r"f:\Physics Practice Material"
failed_pdfs = [
    r"9. Electronics\Electronics 01.pdf",
    r"10. Physics Of Solids\Physics Of Solids 01.pdf",
    r"12. Motion (Kinematics)\Motion (Kinematics) 03.pdf",
    r"14. Dynamics\Dynamics 01.pdf",
    r"15. Work, Power & Energy\Work, Power & Energy 01.pdf",
    r"15. Work, Power & Energy\Work, Power & Energy 02.pdf",
    r"16. Circular & Rotational Motion\Circular & Rotational Motion 01.pdf",
    r"17. Fluid Mechanics\Fluid Mechanics 01.pdf",
    r"19. Waves\Waves 01.pdf",
    r"20. Measurements\Measurements 01.pdf",
    r"21. Physical Optics\Physical Optics 01.pdf",
]

out_path = r"f:\Physics Practice Material\scratch\failed_pages_text.txt"
with open(out_path, "w", encoding="utf-8") as out:
    for rel_path in failed_pdfs:
        path = os.path.join(base_dir, rel_path)
        out.write(f"=== {rel_path} ===\n")
        if os.path.exists(path):
            doc = fitz.open(path)
            # Print text of last 2 pages
            for p_idx in range(max(0, len(doc)-2), len(doc)):
                page = doc[p_idx]
                out.write(f"--- Page {p_idx+1} ---\n")
                out.write(page.get_text() + "\n")
            doc.close()
        else:
            out.write("File not found!\n")
        out.write("\n")
print("Saved text of last pages to", out_path)
