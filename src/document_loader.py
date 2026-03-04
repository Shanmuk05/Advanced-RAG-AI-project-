import fitz

def load_pdf(file_path):
    doc = fitz.open(file_path)
    pages = []
    for page in doc:
        text = page.get_text()
        pages.append(text)
    return pages