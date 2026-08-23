import unittest
from models.resume_parser import parse_resume
from models.job_description_parser import parse_job_description
from models.resume_scorer import score_resume, generate_feedback


class TestResumeScorer(unittest.TestCase):
    def test_score_resume(self):
        resume_text = "John Doe\nSoftware Engineer\nSkills: Python, Java"
        job_description_text = "Looking for a Software Engineer with experience in Python and Java."

        resume_doc = parse_resume(resume_text)
        job_description_doc = parse_job_description(job_description_text)

        score = score_resume(resume_doc, job_description_doc)
        self.assertGreater(score['total_score'], 0)

    def test_feedback_prioritizes_explicit_job_skills(self):
        resume_text = """Jane Doe
Email: jane@example.com
Skills: Python, Flask
Experience: Built a Flask application.
Education: BSc Computer Science"""
        resume_doc = parse_resume(resume_text)
        job_doc = parse_job_description(
            'Build web applications in a collaborative team.',
            job_skills_text='Python, Flask, SQL'
        )

        feedback = generate_feedback(resume_doc, job_doc)

        self.assertIn('python', feedback['matched_skills'])
        self.assertIn('sql', feedback['missing_skills'])
        advice = ' '.join(item['detail'] for item in feedback['priorities'])
        self.assertNotIn('collaborative', advice)


if __name__ == '__main__':
    unittest.main()
