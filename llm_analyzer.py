import requests


def analyze_resume_llm(text):

    prompt = f"""
You are an AI Resume Analyzer.

Create a SHORT and CLEAN summary for hiring managers.

FORMAT:

### Candidate Summary

Core Skills:
- Only 5–8 important skills

Experience:
- Role + years + company

Key Work:
- What candidate actually did

Top Projects:
- 2 most important projects

Education:
- Degree + college

Strengths:
- Key strengths

Gaps:
- Missing skills for AI roles

STRICT:
- No repetition
- No long paragraphs
- No guessing

Resume:
{text}
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "gpt-oss:20b",
            "prompt": prompt,
            "stream": False,
            "options": {"temperature": 0.2}
        }
    )

    return response.json()["response"]