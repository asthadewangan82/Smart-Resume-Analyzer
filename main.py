from analyzer import ResumeAnalyzer


with open("resume.txt","r") as file:
    resume = file.read()


skills = [
    "Python",
    "OOP",
    "SQL",
    "Machine Learning",
    "HTML"
]


analyzer = ResumeAnalyzer(resume, skills)


matched, missing, score = analyzer.analyze_resume()


print("\nResume Analysis Report")
print("----------------------")


print("\nMatched Skills:")

for skill in matched:
    print("-", skill)


print("\nMissing Skills:")

for skill in missing:
    print("-", skill)


print("\nMatch Score:", round(score,2), "%")