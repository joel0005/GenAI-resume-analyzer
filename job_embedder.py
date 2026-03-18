import sqlite3
from embedding_model import get_embedding


def load_jobs():

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT role, skills FROM jobs")
    jobs = cursor.fetchall()

    conn.close()

    job_texts = []

    for role, skills in jobs:
        text = role + " " + skills
        job_texts.append(text)

    return jobs, job_texts


def create_job_embeddings():

    jobs, job_texts = load_jobs()

    embeddings = [get_embedding(text) for text in job_texts]

    return jobs, embeddings


# 🔥 NEW: GET ALL SKILLS FROM DB
def get_all_skills_from_db():

    conn = sqlite3.connect("jobs.db")
    cursor = conn.cursor()

    cursor.execute("SELECT skills FROM jobs")
    rows = cursor.fetchall()

    conn.close()

    all_skills = set()

    for row in rows:
        skills = row[0].split(",")
        for s in skills:
            all_skills.add(s.strip().lower())

    return list(all_skills)