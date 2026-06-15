class ResumeAnalyzer:

    def __init__(self, resume_text, required_skills):
        self.resume_text = resume_text.lower()
        self.required_skills = required_skills


    def find_skills(self):
        matched_skills = []

        for skill in self.required_skills:
            if skill.lower() in self.resume_text:
                matched_skills.append(skill)

        return matched_skills


    def analyze_resume(self):

        matched = self.find_skills()

        missing = []

        for skill in self.required_skills:
            if skill not in matched:
                missing.append(skill)

        score = (len(matched) / len(self.required_skills)) * 100

        return matched, missing, score           