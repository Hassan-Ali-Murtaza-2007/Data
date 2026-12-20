import fitz
import os

pdfs = [
    r"7. Nuclear Physics\Nuclear Physics 01.pdf",
    r"7. Nuclear Physics\Nuclear Physics 02.pdf",
    r"7. Nuclear Physics\Nuclear Physics 03.pdf",
    r"7. Nuclear Physics\Nuclear Physics 04.pdf",
]

base_dir = r"f:\Physics Practice Material"

for pdf in pdfs:
    path = os.path.join(base_dir, pdf)
    print(f"=== {pdf} ===")
    try:
        doc = fitz.open(path)
        page = doc[-1]
        tables = page.find_tables()
        for i, table in enumerate(tables.tables):
            data = table.extract()
            print(f"Table {i+1}:")
            for row in data:
                print(row)
    except Exception as e:
        print(f"Error {pdf}: {e}")
    print()
