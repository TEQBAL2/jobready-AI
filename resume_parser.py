import fitz  # PyMuPDF for PDF
import docx
import re
import os

# --- Extract text from PDF ---
def extract_text_from_pdf(file_path):
    text = ""
    try:
        with fitz.open(file_path) as pdf:
            for page in pdf:
                text += page.get_text()
    except Exception as e:
        print(f"Error reading PDF: {e}")
    return text

# --- Extract text from DOCX ---
def extract_text_from_docx(file_path):
    text = ""
    try:
        doc = docx.Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
    except Exception as e:
        print(f"Error reading DOCX: {e}")
    return text

# --- Clean text ---
def clean_text(text):
    text = re.sub(r'\s+', ' ', text)  # remove extra spaces
    return text.strip()

# --- Extract skills (basic keyword matching) ---
def extract_skills(text):
    skills_list = [
        "Python", "Java", "C++", "SQL", "Machine Learning", "Data Science",
        "HTML", "CSS", "JavaScript", "React", "Node.js", "AWS", "Docker", "Kubernetes"
    ]
    found = []
    for skill in skills_list:
        if skill.lower() in text.lower():
            found.append(skill)
    return list(set(found))

# --- Main Function ---
def parse_resume(file_path):
    if not os.path.isfile(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    file_ext = os.path.splitext(file_path)[1].lower()
    if file_ext == ".pdf":
        text = extract_text_from_pdf(file_path)
    elif file_ext == ".docx":
        text = extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file format. Please use PDF or DOCX.")

    if not text:
        raise ValueError("No text could be extracted from this file.")

    text = clean_text(text)
    skills = extract_skills(text)

    return {
        "raw_text": text[:500] + "...",  # preview first 500 chars
        "skills": skills
    }

# --- Example Usage ---
if __name__ == "__main__":
    # Put your resume in the same folder or use full path
    file_path = "sample_resume.pdf"  # replace with your file name/path

    try:
        resume_data = parse_resume(file_path)
        print("Extracted Skills:", resume_data["skills"])
        print("Resume Preview:", resume_data["raw_text"])
    except Exception as e:
        print("Error:", e)
