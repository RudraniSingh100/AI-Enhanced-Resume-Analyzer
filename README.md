# AI Resume Analyzer with ATS Match Scoring

An AI-powered web application that analyzes resumes against job descriptions and generates an **ATS-style Resume Match Score**, helping candidates understand how well their resume aligns with a specific role.

The system uses **NLP-inspired keyword extraction and semantic-style similarity scoring** to simulate how modern Applicant Tracking Systems (ATS) screen resumes.

## Deploy anywhere

This repository is deployment-portable, so the application code does not change between hosts. Set a strong `SECRET_KEY` in your hosting provider's environment-variable dashboard.

| Host | What to use |
| --- | --- |
| Vercel | Import this repository. Vercel detects `wsgi.py`; static assets are in `public/`. |
| Render | Create a Blueprint; `render.yaml` configures the build and start command. |
| Railway, Heroku, or similar PaaS | The `Procfile` starts Gunicorn. |
| Any Docker host (Fly.io, Google Cloud Run, DigitalOcean, etc.) | Build from the included `Dockerfile`; it listens on the host-provided `PORT` (or port 8000 locally). |

The service does not persist uploaded resumes, which is appropriate for privacy and serverless/free hosting. For an attractive resume entry, use: **AI Resume Analyzer — Live Demo | GitHub** and hyperlink “Live Demo” to the deployed URL and “GitHub” to this repository.

---

## 🚀 Getting Started

### 1️⃣ Prerequisites
Make sure you have the following installed:
- Python 3.8 or higher
- pip (comes with Python)
- Git

---

### 2️⃣ Clone the Repository
```sh
git clone https://github.com/rudranisingh100/AI_Resume_Analyzer.git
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
- Missing section detection
- Resume improvement suggestions

---

## 🧠 How It Works
The analysis is based on:
- TF-IDF skill similarity
- Experience relevance
- Education alignment
- Keyword & entity overlap
- Resume structure completeness  
  (Skills, Experience, Education, Projects)

All factors contribute to a final **ATS-style match percentage**.

---

## 📊 Output
- Resume Match Score
- Skills / Experience / Education scores
- Missing sections
- Actionable feedback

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
│-- vercel.json
│-- README.md
│-- run.py
```

---

## 🚀 Enhancements
- Explicit ATS-style scoring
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
