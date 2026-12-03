import re

STOP_WORDS = {
    'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from', 'in',
    'is', 'of', 'on', 'or', 'that', 'the', 'to', 'with', 'you', 'your',
    'will', 'our', 'we', 'this', 'these', 'those', 'their', 'they', 'role',
    'candidate', 'work', 'working', 'team', 'ability', 'required', 'preferred',
    'including', 'related', 'good', 'strong', 'real', 'world', 'full', 'time',
    'years', 'year', 'knowledge', 'using', 'through', 'across', 'responsible'
}

def extract_keywords(text):
    return {
        word.lower() for word in re.findall(r"[A-Za-z][A-Za-z0-9+#.-]*", text)
        if len(word) > 1 and word.lower() not in STOP_WORDS
    }


def extract_list_items(text):
    """Prefer the explicit skills field over prose from a job posting."""
    return [
        item.strip().lower()
        for item in re.split(r'[,;\n|•/]+', text)
        if item.strip() and len(item.strip()) > 1
    ]

def parse_job_description(job_description_text, job_responsibilities_text='', job_experience_text='', job_skills_text='', job_education_text='', job_title=''):
    combined_text = f"{job_description_text} {job_responsibilities_text} {job_experience_text} {job_skills_text} {job_education_text}"
    keywords = extract_keywords(combined_text)
    required_skills = extract_list_items(job_skills_text)
    return {
        'title': job_title,
        'text': job_description_text,
        'responsibilities': job_responsibilities_text,
        'experience': job_experience_text,
        'skills': job_skills_text,
        'education': job_education_text,
        'keywords': keywords,
        'required_skills': required_skills
    }
