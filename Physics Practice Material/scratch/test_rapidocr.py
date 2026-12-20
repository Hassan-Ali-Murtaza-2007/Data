from rapidocr_onnxruntime import RapidOCR

engine = RapidOCR()
img_path = r"f:\Physics Practice Material\scratch\atomic_physics_01_page1.png"
result, elapse_list = engine(img_path)

if result:
    for line in result:
        print(line)
else:
    print("No text detected or error")
