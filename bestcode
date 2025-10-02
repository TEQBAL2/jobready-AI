import streamlit as st
import re
import spacy
import PyPDF2
import docx
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==============================
# Streamlit Page Setup
# ==============================
st.set_page_config(page_title="JobReady AI", layout="wide", page_icon="🚀")

# ==============================
# Custom CSS
# ==============================
st.markdown(
    """
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap" rel="stylesheet">
    <style>
    body, .stApp {
        font-family: 'Inter', sans-serif;
        background: #f8f9fa;
    }
    .jr-banner {
        display: flex;
        align-items: center;
        gap: 15px;
        padding: 20px;
        background: #0b6cff;
        color: white;
        border-radius: 12px;
        margin-bottom: 20px;
    }
    .jr-logo {
        font-weight: 700;
        font-size: 26px;
    }
    .jr-title {
        font-size: 22px;
        font-weight: 600;
    }
    .jr-sub {
        font-size: 14px;
        opacity: 0.9;
    }
    .jr-card {
        background: white;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.06);
        margin-bottom: 20px;
    }
    .skill-chip {
        display: inline-block;
        padding: 6px 12px;
        background: #e9f2ff;
        color: #0b6cff;
        border-radius: 20px;
        margin: 4px;
        font-size: 14px;
        font-weight: 500;
    }
    .ats-outer {
        background: #eee;
        border-radius: 10px;
        height: 22px;
        width: 100%;
        margin-top: 8px;
    }
    .ats-inner {
        height: 22px;
        border-radius: 10px;
        text-align: center;
        color: white;
        font-size: 13px;
        font-weight: 600;
        line-height: 22px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ==============================
# Banner
# ==============================
# ==============================
# Premium Banner
# ==============================
st.markdown("""
<div class="jr-banner">
  <div class="jr-logo">🚀</div>
  <div>
    <div class="jr-title">JobReady AI</div>
    <div class="jr-sub">Your Professional Resume Analyzer</div>
  </div>
</div>
""", unsafe_allow_html=True)

# Updated CSS (put inside your <style> block, replacing old .jr-banner)
st.markdown(
    """
    <style>
    .jr-banner {
        display: flex;
        align-items: center;
        gap: 18px;
        padding: 28px;
        background: linear-gradient(135deg, #0d1b2a, #1b263b, #415a77);
        color: white;
        border-radius: 16px;
        margin-bottom: 25px;
        box-shadow: 0 4px 20px rgba(0,0,0,0.25);
    }
    .jr-logo {
        font-weight: 700;
        font-size: 30px;
        background: linear-gradient(135deg, #ffd700, #f6c90e);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .jr-title {
        font-size: 28px;
        font-weight: 700;
        letter-spacing: 0.5px;
        color: #ffffff;
        text-shadow: 0px 2px 6px rgba(0,0,0,0.35);
    }
    .jr-sub {
        font-size: 15px;
        opacity: 0.85;
        margin-top: 2px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ==============================
# Sidebar Inputs
# ==============================
with st.sidebar:
    st.header("⚙️ Inputs")
    uploaded = st.file_uploader("Upload Resume (PDF/DOCX)", type=["pdf", "docx"], key="resume")
    job_desc = st.text_area("Paste Job Description", height=120, key="job_desc")
    analyze = st.button("Analyze Resume")

# ==============================
# NLP + Resume Parsing
# ==============================
nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(file):
    text = ""
    reader = PyPDF2.PdfReader(file)
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def extract_text_from_docx(file):
    doc = docx.Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

def extract_contact_info(text):
    email = re.findall(r"\S+@\S+", text)
    phone = re.findall(r"\+?\d[\d -]{8,}\d", text)
    return {"email": email[0] if email else None, "phone": phone[0] if phone else None}

def extract_sections(text):
    sections = {
        "Education": [],
        "Experience": [],
        "Skills": [],
        "Projects": [],
        "Other": []
    }
    lines = text.split("\n")
    current_section = "Other"
    for line in lines:
        l = line.strip().lower()
        if "education" in l:
            current_section = "Education"
        elif "experience" in l or "internship" in l:
            current_section = "Experience"
        elif "skill" in l:
            current_section = "Skills"
        elif "project" in l:
            current_section = "Projects"
        sections[current_section].append(line.strip())
    return sections

def parse_resume(file):
    if file.name.endswith(".pdf"):
        text = extract_text_from_pdf(file)
    elif file.name.endswith(".docx"):
        text = extract_text_from_docx(file)
    else:
        return None, None
    contact = extract_contact_info(text)
    sections = extract_sections(text)
    return contact, sections

def match_job_description(resume_text, job_desc):
    vectorizer = TfidfVectorizer().fit_transform([resume_text, job_desc])
    similarity = cosine_similarity(vectorizer[0:1], vectorizer[1:2])[0][0]
    return round(similarity * 100, 2)

# ==============================
# Main App Logic
# ==============================
if analyze and uploaded:
    with st.spinner("🔍 Analyzing Resume..."):
        contact, sections = parse_resume(uploaded)

        if not sections:
            st.error("❌ Could not parse this file format.")
        else:
            st.success("✅ Resume Analyzed Successfully!")

            # Personal Info
            st.markdown('<div class="jr-card">', unsafe_allow_html=True)
            st.subheader("👤 Personal Information")
            st.write(f"**Email:** {contact.get('email')}")
            st.write(f"**Phone:** {contact.get('phone')}")
            st.markdown("</div>", unsafe_allow_html=True)

            # Education
            st.markdown('<div class="jr-card">', unsafe_allow_html=True)
            st.subheader("🎓 Education")
            st.write("\n".join(sections["Education"]) if sections["Education"] else "Not Found")
            st.markdown("</div>", unsafe_allow_html=True)

            # Experience
            st.markdown('<div class="jr-card">', unsafe_allow_html=True)
            st.subheader("💼 Experience")
            st.write("\n".join(sections["Experience"]) if sections["Experience"] else "Not Found")
            st.markdown("</div>", unsafe_allow_html=True)

            # Skills
            st.markdown('<div class="jr-card">', unsafe_allow_html=True)
            st.subheader("🛠 Skills")
            if sections["Skills"]:
                skills_html = "".join([f"<span class='skill-chip'>{s}</span>" for s in sections["Skills"]])
                st.markdown(skills_html, unsafe_allow_html=True)
            else:
                st.write("Not Found")
            st.markdown("</div>", unsafe_allow_html=True)

            # Projects
            st.markdown('<div class="jr-card">', unsafe_allow_html=True)
            st.subheader("📂 Projects")
            st.write("\n".join(sections["Projects"]) if sections["Projects"] else "Not Found")
            st.markdown("</div>", unsafe_allow_html=True)

            # ATS Score
            if job_desc.strip():
                score = match_job_description(" ".join(sum(sections.values(), [])), job_desc)
                st.markdown('<div class="jr-card">', unsafe_allow_html=True)
                st.subheader("📊 ATS Match Score")
                st.metric(label="Match %", value=f"{score}%")

                if score < 50:
                    st.warning("⚠️ Low match. Consider adding more relevant skills/keywords.")
                elif score < 75:
                    st.info("🔹 Decent match. Optimize keywords for a better chance.")
                else:
                    st.success("✅ Strong match! Your resume is highly relevant.")
                st.markdown("</div>", unsafe_allow_html=True)

else:
    st.info("📂 Please upload a resume and click **Analyze Resume** to begin.")
