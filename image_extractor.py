import fitz  # PyMuPDF

def extract_images(pdf_path):
    doc = fitz.open(pdf_path)
    image_paths = []

    for page_num in range(len(doc)):
        page = doc[page_num]
        images = page.get_images()

        for i, img in enumerate(images):
            xref = img[0]
            pix = fitz.Pixmap(doc, xref)

            img_name = f"images/page{page_num+1}_{i}.png"
            pix.save(img_name)
            image_paths.append(img_name)

    return image_paths