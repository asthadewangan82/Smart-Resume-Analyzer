import re


class JobAnalyzer:

    def __init__(self, job_description):
        self.job_description = job_description.lower()


    def extract_keywords(self):

        keywords = [
            "python",
            "fastapi",
            "flask",
            "django",
            "sql",
            "postgresql",
            "docker",
            "kubernetes",
            "aws",
            "api",
            "git",
            "rest",
            "machine learning",
            "data structures"
        ]

        found_skills = []


        for skill in keywords:

            if skill in self.job_description:
                found_skills.append(skill)


        return found_skills