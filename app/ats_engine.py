class ATSEngine:

    def __init__(self, resume_skills, job_skills):
        self.resume_skills = resume_skills
        self.job_skills = job_skills


    def calculate_score(self):

        if len(self.job_skills) == 0:
            return 0


        matched = []


        for skill in self.job_skills:

            if skill.lower() in self.resume_skills:
                matched.append(skill)


        score = (len(matched) / len(self.job_skills)) * 100


        return round(score, 2), matched



    def missing_skills(self):

        missing = []


        for skill in self.job_skills:

            if skill.lower() not in self.resume_skills:
                missing.append(skill)


        return missing