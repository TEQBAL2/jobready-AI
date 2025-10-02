from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from resume_parser import parse_resume

# Sample Job Description (you can replace with any JD text)
job_description = """
We are looking for a Data Scientist with experience in Python, SQL, Machine Learning,
Data Analysis, and Statistics. Knowledge of AWS, Docker, and Tableau is a plus.
"""

def calculate_ats_score(resume_text, jd_text):
    documents = [resume_text, jd_text]
    vectorizer = TfidfVectorizer(stop_words='english')
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    score = round(float(similarity[0][0]) * 100, 2)
    return score

def find_skill_gaps(resume_skills, jd_text):
    jd_keywords = [word.lower() for word in jd_text.split()]
    missing = []
    for skill in jd_keywords:
        if skill.isalpha() and skill not in [s.lower() for s in resume_skills]:
            missing.append(skill)
    return list(set(missing))

if __name__ == "__main__":
    resume_file = "sample_resume.pdf"  # put your file name here
    resume_data = parse_resume(resume_file)
    resume_text = resume_data["raw_text"]
    resume_skills = resume_data["skills"]

    ats_score = calculate_ats_score(resume_text, job_description)
    missing_skills = find_skill_gaps(resume_skills, job_description)

    print("\n📊 ATS Results")
    print(f"Matching Score: {ats_score}%")
    print(f"✅ Skills Found: {resume_skills}")
    print(f"❌ Missing Skills (from JD): {missing_skills}")
