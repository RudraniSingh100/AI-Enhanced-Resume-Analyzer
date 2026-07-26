import re

STOP_WORDS = {
    'a', 'an', 'and', 'are', 'as', 'at', 'be', 'by', 'for', 'from', 'in',
    'is', 'of', 'on', 'or', 'that', 'the', 'to', 'with', 'you', 'your'
}

def extract_keywords(text):
    return {
        word.lower() for word in re.findall(r"[A-Za-z][A-Za-z0-9+#.-]*", text)
        if len(word) > 1 and word.lower() not in STOP_WORDS
    }

def parse_job_description(job_description_text, job_responsibilities_text='', job_experience_text='', job_skills_text='', job_education_text=''):
    combined_text = f"{job_description_text} {job_responsibilities_text} {job_experience_text} {job_skills_text} {job_education_text}"
    keywords = extract_keywords(combined_text)
    return {
        'text': job_description_text,
        'responsibilities': job_responsibilities_text,
        'experience': job_experience_text,
        'skills': job_skills_text,
        'education': job_education_text,
        'keywords': keywords
    }
