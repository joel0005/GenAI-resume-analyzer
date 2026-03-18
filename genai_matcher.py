from embedding_model import get_embedding
from job_embedder import create_job_embeddings
from faiss_index import create_index, search

# Build index once
jobs, job_embeddings = create_job_embeddings()
index = create_index(job_embeddings)


def match_jobs_genai(resume_text, resume_skills):

    query_embedding = get_embedding(resume_text)

    distances, indices = search(index, query_embedding, k=10)

    results = []
    seen_roles = set()

    for dist, i in zip(distances, indices):

        role, skills = jobs[i]

        # 🔥 REMOVE DUPLICATES
        if role in seen_roles:
            continue
        seen_roles.add(role)

        job_skills = [s.strip().lower() for s in skills.split(",")]

        overlap = len(set(resume_skills) & set(job_skills))

        # 🔥 STRICT FILTER
        if overlap == 0:
            continue

        score = int((overlap / len(job_skills)) * 100)

        # 🔥 ONLY FULL MATCH = 100%
        if overlap == len(job_skills):
            score = 100
        else:
            score = min(score, 90)

        results.append((role, score))

    return results