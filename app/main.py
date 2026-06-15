from pdf_reader import PDFReader
from analyzer import ResumeAnalyzer
from job_analyzer import JobAnalyzer
from ats_engine import ATSEngine
from resume_improver import ResumeImprover


# Resume Read

pdf = PDFReader("../uploads/Astha_Dewangan__Resume.pdf")

resume_text = pdf.extract_text()


# Resume Skills

analyzer = ResumeAnalyzer(
    resume_text,
    "Python Developer"
)


matched, missing = analyzer.find_skills()


print("Resume Skills:")
print(matched)



# Job Description

job_description = """
We are looking for Python Backend Developer
with FastAPI, SQL, Docker, AWS and REST API experience.
"""


job = JobAnalyzer(job_description)


required_skills = job.extract_keywords()


print("\nRequired Job Skills:")
print(required_skills)



# ATS Engine

ats = ATSEngine(
    matched,
    required_skills
)


score, matched_job_skills = ats.calculate_score()

missing_job_skills = ats.missing_skills()


print("\n========== ATS REPORT ==========")

print("ATS Score:", score,"%")

print("Matched Skills:")
print(matched_job_skills)

print("Missing Skills:")
print(missing_job_skills)

improver = ResumeImprover(
    missing_job_skills
)


suggestions = improver.generate_suggestions()


print("\nResume Improvement Suggestions:")

for item in suggestions:
    print("-", item)