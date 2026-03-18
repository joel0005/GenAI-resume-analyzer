import sqlite3

# create database file
conn = sqlite3.connect("jobs.db")

cursor = conn.cursor()

# create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS jobs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    role TEXT,
    skills TEXT
)
""")

# insert data
jobs_data = [
    ("AI Engineer", "python,machine learning,deep learning,object detection,image processing,data annotation,model accuracy,RAG,LLM integration"),
    ("ML Engineer", "python,tensorflow,pytorch,powerBI,Data collection,regression,k-means clustering"),
    ("Computer Vision Engineer", "computer vision,yolo,opencv,depth-camera,camera calibration,ROS technology"),
    ("Data Scientist", "python,statistics,machine learning,maths,nlp")
]

cursor.executemany(
    "INSERT INTO jobs (role, skills) VALUES (?, ?)",
    jobs_data
)

conn.commit()
conn.close()

print("Database created successfully")