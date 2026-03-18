from flask import Flask, render_template, request
import os

from resume_parser import extract_text_from_pdf
from llm_analyzer import analyze_resume_llm
from genai_matcher import match_jobs_genai
from job_embedder import get_all_skills_from_db

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


@app.route("/")
def home():
    return render_template("index.html", report=None, jobs=None, message=None)


@app.route("/analyze", methods=["POST"])
def analyze():

    file = request.files["resume"]

    filepath = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(filepath)

    text = extract_text_from_pdf(filepath)
    text = text[:3000]

    # 🔥 AI SUMMARY
    report = analyze_resume_llm(text)

    # 🔥 DB SKILL DETECTION (STRICT)
    db_skills = get_all_skills_from_db()
    text_lower = text.lower()

    detected_skills = []

    for skill in db_skills:
        if skill in text_lower:
            detected_skills.append(skill)

    print("Detected Skills:", detected_skills)

    # 🔥 JOB MATCH
    jobs = match_jobs_genai(text, detected_skills)

    # 🔥 FILTER WEAK MATCHES
    strong_jobs = [j for j in jobs if j[1] >= 50]

    if not strong_jobs:
        jobs = []
        message = "❌ Your profile does not meet required skill threshold"
    else:
        jobs = strong_jobs
        message = None

    return render_template(
        "index.html",
        report=report,
        jobs=jobs,
        message=message
    )


if __name__ == "__main__":
    app.run(debug=True)