**#  GenAI Resume Analyzer + Job Match Engine**

A **production-style AI system** that analyzes resumes using LLMs and matches candidates to jobs using a **deterministic, database-driven pipeline**.

---

**#  Features**

*  Resume parsing (PDF → text)
*  GenAI-powered resume understanding (Ollama LLM)
*  Clean candidate summary (HR-friendly)
*  Database-driven skill extraction
*  FAISS-based semantic job search
*  Strict job matching (no hallucination)
*  Rejects unqualified candidates

---

**#  System Architecture**

```
Resume (PDF)
    ↓
Text Extraction (pdfplumber)
    ↓
 ┌───────────────┬────────────────────┐
 │               │                    │
 ↓               ↓                    ↓
LLM (Ollama)   DB Skill Filter     Embedding Model
Summary        (Trusted Skills)    (MiniLM)
 │               │                    │
 ↓               ↓                    ↓
Clean Report   Skills List        FAISS Search
        ↓               ↓           ↓
        └───────────────┴───────────┘
                        ↓
                 Job Matching Engine
                        ↓
                Threshold Filtering
                        ↓
                     UI Output
```

---

#  How It Works

## 1. Resume Parsing

Extracts text from PDF using `pdfplumber`.

## 2. LLM Analysis (GenAI)

Uses **Ollama (gpt-oss:20b)** to generate a structured candidate summary:

* Skills
* Experience
* Projects
* Education
* Strengths & gaps

👉 LLM is used only for **understanding**, not for decision-making.

---

## 3. Skill Extraction (DB-based)

Only skills present in the database are considered:

```
Resume Skills ∩ DB Skills → Valid Skills
```

This prevents hallucination and ensures consistency.

---

## 4. Embedding + FAISS Search

* Convert resume → vector (MiniLM)
* Convert jobs → vectors
* Use FAISS to find similar job roles

---

## 5. Job Matching Logic

```
Match Score = (Common Skills) / (Total Job Skills)
```

Rules:

*  Ignore zero match
*  100% only if all skills match
*  Partial matches capped (< 100%)
*  Remove duplicate roles

---

## 6. Filtering

Only strong matches are shown:

```
score >= 50%
```

Otherwise:

```
❌ Candidate not suitable
```

---

#  Example Output

##  Job Match

```
AI Engineer → 85%
Computer Vision Engineer → 78%
```

**##  Candidate Summary**

```
Core Skills:
Python, OpenCV, CNN, NLP

Experience:
AI Developer – TANSAM

Projects:
Captcha Recognition, Chatbot

Strengths:
Strong CV background

Gaps:
Needs deployment experience
```

---

#  Installation

## 1. Clone repo

```
git clone https://github.com/yourusername/genai-resume-analyzer.git
cd genai-resume-analyzer
```

## 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate
```

## 3. Install dependencies

```
pip install -r requirements.txt
```

---

# 🧠 Setup Ollama

Install Ollama:

👉 https://ollama.com

Run model:

```
ollama run gpt-oss:20b
```

---

**#  Setup Database**

```
python create_db.py
```

---

#  Run Application

```
python app.py
```

Open:

```
http://127.0.0.1:5000
```

---

#  Key Design Decisions

| Component      | Purpose                |
| -------------- | ---------------------- |
| LLM            | Resume understanding   |
| DB             | Ground truth skills    |
| FAISS          | Fast similarity search |
| Matching Logic | Explainable scoring    |

---

#  Why This Project is Strong

* Hybrid AI architecture (LLM + deterministic logic)
* Prevents hallucination
* Explainable and recruiter-friendly
* Real-world hiring use case

---

#  Future Improvements

* Skill gap analysis (missing skills)
* Match explanation (why selected)
* Multi-candidate ranking
* ATS score improvements

---

#  Author

Built as a **GenAI + NLP production project** for AI Engineer roles.
