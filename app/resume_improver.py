class ResumeImprover:


    def __init__(self, missing_skills):
        self.missing_skills = missing_skills


    def generate_suggestions(self):

        suggestions = []


        for skill in self.missing_skills:

            if skill == "aws":

                suggestions.append(
                    "Add cloud deployment experience using AWS services."
                )


            elif skill == "docker":

                suggestions.append(
                    "Mention Docker containerization experience in projects."
                )


            elif skill == "rest":

                suggestions.append(
                    "Highlight REST API development experience."
                )


            else:

                suggestions.append(
                    f"Add projects or experience related to {skill}."
                )


        return suggestions