import json


class ResumeAnalyzer:

    def __init__(self, resume_text, role):
        self.resume_text = resume_text.lower()
        self.role = role


    def load_skills(self):

        with open("../data/skills.json", "r") as file:
            skills_data = json.load(file)

        return skills_data[self.role]


    def find_skills(self):

        required_skills = self.load_skills()

        matched = []
        missing = []

        for skill in required_skills:

            if skill.lower() in self.resume_text:
                matched.append(skill)

            else:
                missing.append(skill)

        return matched, missing


    def ats_score(self):

        matched, missing = self.find_skills()

        total = len(matched) + len(missing)

        score = (len(matched) / total) * 100

        return round(score, 2)