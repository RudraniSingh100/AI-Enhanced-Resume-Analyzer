import unittest
from unittest.mock import MagicMock, patch
from models.resume_parser import parse_resume
from models.job_description_parser import parse_job_description
from models.resume_scorer import score_resume, generate_feedback
from models.ai_reviewer import generate_ai_review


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

    def test_ai_review_requires_explicit_configuration(self):
        review = generate_ai_review({}, {}, {}, api_key=None, model=None)

        self.assertEqual(review['status'], 'unavailable')
        self.assertIn('not configured', review['message'])

    @patch('openai.OpenAI')
    def test_ai_review_uses_non_persistent_request(self, openai_client):
        client = MagicMock()
        client.responses.create.return_value.output_text = '- Relevant Python experience\n- Add SQL evidence\n- Quantify one project outcome'
        openai_client.return_value = client

        review = generate_ai_review(
            {'full_text': 'Jane Doe\njane@example.com\nPython'},
            {'title': 'Backend Developer', 'text': 'Build APIs', 'skills': 'Python, SQL', 'experience': '', 'education': ''},
            {'total_score': 60, 'skills_score': 70, 'experience_score': 50, 'education_score': 40},
            api_key='test-key', model='test-model'
        )

        self.assertEqual(review['status'], 'complete')
        self.assertIn('Relevant Python', review['text'])
        self.assertFalse(client.responses.create.call_args.kwargs['store'])


if __name__ == '__main__':
    unittest.main()
