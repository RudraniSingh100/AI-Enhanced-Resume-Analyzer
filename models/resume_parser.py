import docx
import re

SECTION_HEADINGS = {
    'skills': ('skills', 'technical skills', 'core competencies', 'competencies'),
    'experience': ('experience', 'work experience', 'professional experience', 'employment history', 'work history'),
    'education': ('education', 'academic background', 'qualifications'),
}


def extract_text_from_docx(docx_file):
    doc = docx.Document(docx_file)
    full_text = []
    for para in doc.paragraphs:
        full_text.append(para.text)
    return '\n'.join(full_text)


def _normalise_heading(line):
    return re.sub(r'[^a-z ]', '', line.lower()).strip()


def extract_section(text, section_title):
    """Extract a section without allowing it to run into the next heading."""
    aliases = SECTION_HEADINGS[section_title]
    all_headings = {heading for values in SECTION_HEADINGS.values() for heading in values}
    section, in_section = [], False

    for line in text.splitlines():
        heading = _normalise_heading(line)
        matching_alias = next((alias for alias in aliases if heading == alias or heading.startswith(f'{alias} ')), None)
        if matching_alias:
            in_section = True
            inline_content = re.sub(rf'^\s*{re.escape(matching_alias)}\s*[:\-–]?\s*', '', line, flags=re.IGNORECASE)
            if inline_content.strip():
                section.append(inline_content)
            continue
        if in_section and any(heading == item or heading.startswith(f'{item} ') for item in all_headings):
            break
        if in_section:
            section.append(line)

    return "\n".join(section).strip()


def parse_resume(resume_text):
    skills = extract_section(resume_text, 'skills')
    experience = extract_section(resume_text, 'experience')
    education = extract_section(resume_text, 'education')

    return {
        'skills': skills.lower(),
        'experience': experience.lower(),
        'education': education.lower(),
        # Capitalized terms provide a lightweight proxy for named entities without
        # requiring a large language model at application startup.
        'entities': [entity.lower() for entity in re.findall(r'\b[A-Z][A-Za-z0-9+.#-]*\b', resume_text)],
        'full_text': resume_text
    }
