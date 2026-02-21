import fitz
import re
import io
import numpy as np
from PIL import Image
import easyocr

# Initialize EasyOCR ONCE (important)
reader = easyocr.Reader(['en'], gpu=False)


# ================================
# Extract Questions (Text-based PDF)
# ================================
def extract_questions(pdf_path):

    doc = fitz.open(pdf_path)
    full_text = ""

    for page in doc:
        full_text += page.get_text() + "\n"

    questions = {}

    # Supports: Q1., Q1, 1., 1), 1 -
    pattern = r"(?:Q\s*)?(\d+)[\.\)\-]"
    parts = re.split(pattern, full_text)

    if len(parts) < 2:
        return {}

    for i in range(1, len(parts), 2):
        q_no = parts[i].strip()
        q_text = parts[i + 1].strip()
        questions[q_no] = q_text

    return questions


# ================================
# Extract Answers (Handwritten OCR)
# ================================
def extract_answers(pdf_path):

    doc = fitz.open(pdf_path)
    answers = {}
    full_text = ""

    for page in doc:

        # Lower resolution to avoid crash
        pix = page.get_pixmap(matrix=fitz.Matrix(1.2, 1.2))
        img_bytes = pix.tobytes("png")

        image = Image.open(io.BytesIO(img_bytes))
        img = np.array(image)

        # EasyOCR detection
        result = reader.readtext(img, detail=0)

        text = " ".join(result)
        full_text += text + "\n"

    pattern = r"(?:Q\s*)?(\d+)[\.\)\-]"
    parts = re.split(pattern, full_text)

    if len(parts) < 2:
        return {}

    for i in range(1, len(parts), 2):
        q_no = parts[i].strip()
        ans_text = parts[i + 1].strip()
        answers[q_no] = ans_text

    return answers