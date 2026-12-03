# AI Resume Analyzer with ATS Match Scoring

An ATS-style resume analysis web application that compares a resume with a job description and produces a transparent match score with tailored recommendations.

The core implementation uses **rule-based section parsing, keyword overlap, and TF-IDF cosine similarity**. An optional LLM-assisted review can add qualitative, evidence-based feedback when the applicant opts in and an API key is configured. This is an educational matching tool, not a replacement for a production ATS or a hiring decision.

## Deploy anywhere

This repository is deployment-portable, so the application code does not change between hosts. Set a strong `SECRET_KEY` in your hosting provider's environment-variable dashboard.

| Host | What to use |
| --- | --- |
| Vercel | Import this repository. Vercel detects `wsgi.py`; static assets are in `public/`. |
| Render | Create a Blueprint; `render.yaml` configures the build and start command. |
| Railway, Heroku, or similar PaaS | The `Procfile` starts Gunicorn. |
| Any Docker host (Fly.io, Google Cloud Run, DigitalOcean, etc.) | Build from the included `Dockerfile`; it listens on the host-provided `PORT` (or port 8000 locally). |

The service does not persist uploaded resumes, which is appropriate for privacy and serverless/free hosting. For an attractive resume entry, use: **AI Resume Analyzer — Live Demo | GitHub** and hyperlink “Live Demo” to the deployed URL and “GitHub” to this repository.

### Enable the optional AI review

The deterministic score works without an API key. To enable the opt-in LLM review, configure these environment variables in your hosting provider:

```sh
OPENAI_API_KEY=your_api_key
OPENAI_MODEL=your_available_text_model
```

The applicant must select **Generate an AI review** before any resume content is sent to the configured provider. The app redacts email addresses and phone numbers before sending the request, sets the request to non-persistent mode, and does not store the uploaded file.

---

## 🚀 Getting Started

### 1️⃣ Prerequisites
Make sure you have the following installed:
- Python 3.9 or higher (Python 3.12 is used for the deployment runtime)
- pip (comes with Python)
- Git

---

### 2️⃣ Clone the Repository
```sh
git clone https://github.com/RudraniSingh100/AI_Resume_Analyzer.git
cd AI_Resume_Analyzer
```

---

### 3️⃣ Create a Virtual Environment
```sh
python -m venv venv
```

Activate it:

**Linux / macOS**
```sh
source venv/bin/activate
```

**Windows**
```sh
venv\Scripts\activate
```

---

### 4️⃣ Install Dependencies
```sh
pip install -r requirements.txt
```

---

### 5️⃣ Run the Application
```sh
python run.py
```

Open your browser:
```
http://127.0.0.1:5000/
```

---

## 🔍 Features
- Upload resumes in **PDF or DOCX**
- Resume parsing into structured sections
- Job description comparison
- **ATS-style Resume Match Score (0–100%)**
- Section-wise scoring
- Resume-section completeness checks
- Matched skills and prioritized improvement recommendations
- Optional opt-in LLM-assisted qualitative review

---

## 🧠 How It Works
The analysis combines the following signals:

- **Keyword overlap (25%)**: overlap between normalized resume and job-description terms.
- **Skills similarity (30%)**: TF-IDF cosine similarity between the resume skills section and required skills.
- **Experience similarity (20%)**: TF-IDF cosine similarity between the experience section and required experience.
- **Education similarity (15%)**: TF-IDF cosine similarity between the education section and required education.
- **Structure completeness (10%)**: detection of common resume sections, such as Skills, Experience, Education, Projects, and contact details.

The output is an **ATS-style match percentage** with explicit skill gaps and practical next steps. Scores are heuristic indicators, not a prediction of hiring outcomes.

### AI scope

The numeric score is transparent and deterministic: it uses scikit-learn TF-IDF scoring and lightweight rules. The optional AI review uses an LLM API for natural-language feedback; it does not alter the numeric score. The current branch does **not** use DistilBERT, spaCy, PyTorch, or locally hosted transformer embeddings.

---

## 📊 Output
- Resume Match Score
- Skills / Experience / Education scores
- Match interpretation: Strong match, Partial match, or Needs tailoring
- Matched and missing required skills
- Prioritized, actionable next steps
- Optional AI-assisted qualitative review, with applicant consent

---

## 🛠️ Tech Stack

### Frontend
- HTML
- CSS
- JavaScript

### Backend
- Python
- Flask
- Flask-WTF

### AI / NLP
- TF-IDF similarity scoring
- scikit-learn
- OpenAI Python SDK (optional LLM review)

### Document Processing
- pypdf
- python-docx

---

## 📁 Project Structure
```
AI_Resume_Analyzer/
│-- app/
│   ├── main/
│   │   ├── routes.py
│   │   ├── forms.py
│   │   └── templates/
│-- models/
│   ├── resume_parser.py
│   ├── job_description_parser.py
│   └── resume_scorer.py
│-- requirements.txt
│-- wsgi.py
│-- public/static/
│-- Dockerfile
│-- Procfile
│-- render.yaml
│-- runtime.txt
│-- vercel.json
│-- README.md
│-- run.py
```

---

## 🚀 Enhancements
- Transparent, weighted ATS-style scoring
- Deployment configurations for serverless, PaaS, and Docker hosts
- Resume structure validation
- Improved feedback clarity

---

## 🔮 Future Scope
- Multiple job comparisons
- User login & history
- Cloud deployment
- Downloadable reports
- Domain-specific NLP models

---

## 📄 License
MIT License

---

## 🧾 Acknowledgement
Inspired by open-source ideas and enhanced with ATS-focused scoring and analysis logic.

---
