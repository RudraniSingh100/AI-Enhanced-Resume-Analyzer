from flask import current_app, render_template
from . import main
from .forms import ResumeForm
from models.resume_parser import parse_resume, extract_text_from_docx
from models.job_description_parser import parse_job_description
from models.resume_scorer import score_resume, generate_feedback
from models.ai_reviewer import generate_ai_review
from werkzeug.utils import secure_filename
import os
from pypdf import PdfReader

ALLOWED_EXTENSIONS = {'pdf', 'docx'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_pdf(pdf_file):
    reader = PdfReader(pdf_file)
    return '\n'.join(page.extract_text() or '' for page in reader.pages)

@main.route('/', methods=['GET', 'POST'])
def index():
    form = ResumeForm()
    if form.validate_on_submit():
        resume_file = form.resume.data
        job_title = form.job_title.data
        job_description = form.job_description.data
        job_responsibilities = form.job_responsibilities.data
        job_experience = form.job_experience.data
        job_skills = form.job_skills.data
        job_education = form.job_education.data

        if resume_file and allowed_file(resume_file.filename):
            filename = secure_filename(resume_file.filename)
            file_extension = filename.rsplit('.', 1)[1].lower()

            if file_extension == 'docx':
                resume_text = extract_text_from_docx(resume_file)
            elif file_extension == 'pdf':
                resume_text = extract_text_from_pdf(resume_file)
            else:
                resume_text = resume_file.read().decode('utf-8', errors='ignore')

            resume_data = parse_resume(resume_text)
            job_description_data = parse_job_description(
                job_description, job_responsibilities, job_experience, job_skills,
                job_education, job_title
            )
            scores = score_resume(resume_data, job_description_data)
            resume_match_score = scores["total_score"]

            analysis = generate_feedback(resume_data, job_description_data)
            ai_review = None
            if form.enable_ai_review.data:
                ai_review = generate_ai_review(
                    resume_data,
                    job_description_data,
                    scores,
                    current_app.config['OPENAI_API_KEY'],
                    current_app.config['OPENAI_MODEL'],
                )

            return render_template(
                'index.html', form=form, scores=scores, analysis=analysis,
                resume_match_score=resume_match_score, ai_review=ai_review
            )

    return render_template('index.html', form=form)
