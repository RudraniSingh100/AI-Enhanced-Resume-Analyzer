from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re


def _tokens(text):
    return set(re.findall(r"[a-z][a-z0-9+#.-]*", text.lower()))


def _format_list(items, limit=5):
    return ', '.join(item.title() for item in items[:limit])

def calculate_similarity(text1, text2):
    if not text1.strip() or not text2.strip():
        return 0.0
    vectors = TfidfVectorizer(stop_words='english').fit_transform([text1, text2])
    return float(cosine_similarity(vectors[0], vectors[1])[0][0])


def check_resume_structure(resume_text):
    sections = {
        'Contact Information': False,
        'Summary or Objective': False,
        'Skills': False,
        'Experience': False,
        'Education': False,
        'Certifications': False,
        'Projects': False
    }

    keywords = {
        'Contact Information': ['contact', 'email', 'phone', 'address'],
        'Summary or Objective': ['summary', 'objective', 'overview', 'profile'],
        'Skills': ['skill', 'competency', 'proficiency'],
        'Experience': ['experience', 'work history', 'professional experience', 'employment history'],
        'Education': ['education', 'academic background', 'qualifications'],
        'Certifications': ['certification', 'certificate', 'certifications'],
        'Projects': ['project', 'projects', 'portfolio']
    }

    lines = resume_text.split('\n')
    for line in lines:
        for section, section_keywords in keywords.items():
            if any(keyword in line.lower() for keyword in section_keywords):
                sections[section] = True

    structure_score = sum(sections.values()) / len(sections) * 100
    return structure_score, sections


def score_resume(resume_data, job_description_data):
    resume_entities = _tokens(resume_data['full_text'])
    job_entities = set(job_description_data['keywords'])

    entity_score = (
        len(resume_entities & job_entities) / len(job_entities) * 100
        if job_entities else 0
    )

    skills_score = calculate_similarity(
        resume_data['skills'], job_description_data['skills']
    ) * 100

    experience_score = calculate_similarity(
        resume_data['experience'], job_description_data['experience']
    ) * 100

    education_score = calculate_similarity(
        resume_data['education'], job_description_data['education']
    ) * 100

    structure_score, sections = check_resume_structure(resume_data['full_text'])

    total_score = 0.25 * entity_score + 0.3 * skills_score + 0.2 * experience_score + 0.15 * education_score + 0.1 * structure_score
    return {
        'total_score': round(total_score, 2),
        'entity_score': round(entity_score, 2),
        'skills_score': round(skills_score, 2),
        'experience_score': round(experience_score, 2),
        'education_score': round(education_score, 2),
        'structure_score': round(structure_score, 2),
        'sections': sections
    }


def generate_feedback(resume_data, job_description_data):
    """Return concise, actionable feedback instead of raw job-description words."""
    scores = score_resume(resume_data, job_description_data)
    resume_text = resume_data['full_text'].lower()
    required_skills = job_description_data['required_skills']
    if not required_skills:
        required_skills = sorted(job_description_data['keywords'])[:8]

    matched_skills = [skill for skill in required_skills if skill in resume_text]
    missing_skills = [skill for skill in required_skills if skill not in resume_text]
    missing_sections = [name for name, present in scores['sections'].items() if not present]
    priorities = []

    if missing_skills:
        priorities.append({
            'title': 'Add the most relevant skills',
            'detail': f"Only include skills you genuinely have: {_format_list(missing_skills)}."
        })
    if scores['experience_score'] < 45:
        priorities.append({
            'title': 'Strengthen experience evidence',
            'detail': 'Add role-specific accomplishments with measurable outcomes and relevant tools.'
        })
    if missing_sections:
        priorities.append({
            'title': 'Complete resume sections',
            'detail': f"Add: {_format_list(missing_sections)}."
        })
    if scores['education_score'] < 45 and job_description_data['education'].strip():
        priorities.append({
            'title': 'Clarify education alignment',
            'detail': 'Make your degree, certifications, and relevant coursework easy to find.'
        })

    total = scores['total_score']
    if total >= 75:
        label, summary = 'Strong match', 'Your resume covers many of the requirements for this role.'
    elif total >= 50:
        label, summary = 'Partial match', 'You have a foundation for this role; tailor the highlighted gaps before applying.'
    else:
        label, summary = 'Needs tailoring', 'Your resume needs clearer evidence of the role’s required skills and experience.'

    return {
        'label': label,
        'summary': summary,
        'matched_skills': matched_skills[:6],
        'missing_skills': missing_skills[:6],
        'priorities': priorities[:3],
        'missing_sections': missing_sections,
    }
