from pathlib import Path
import json
import csv
import os
from dotenv import load_dotenv


load_dotenv()
data_dir = os.getenv("DATA_DIR", "data")  # "data" is used if the setting is missing


jobs = [
    {
        "title": "AI Engineer",
        "company": "Nova",
        "salary": 95000,
        "remote": True,
        "skills": ["python", "fastapi", "rag"],
    },
    {
        "title": "Email Support Agent",
        "company": "Mailly",
        "salary": 30000,
        "remote": True,
        "skills": ["english", "crm"],
    },
    {
        "title": "ML Engineer",
        "company": "Orbit",
        "salary": 110000,
        "remote": False,
        "skills": ["python", "pytorch", "sql"],
    },
    {
        "title": "LLM Application Developer",
        "company": "Nova",
        "salary": 85000,
        "remote": True,
        "skills": ["python", "langgraph", "rag", "docker"],
    },
    {
        "title": "Frontend Developer",
        "company": "Pixel",
        "salary": 60000,
        "remote": True,
        "skills": ["react", "typescript"],
    },
]


def path_save_jobs(jobs, path):
    target = Path(path)
    # Multiple nested folders: target.parent.mkdir(parents=True, exist_ok=True) creates every missing folder in the chain because parents=True is set.
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        # json.dumps(...) produces the JSON text string, and target.write_text(..., encoding="utf-8") handles opening, writing, and closing the file in one call.
        json.dumps(jobs, indent=4),
        encoding="utf-8",
        # "{bad",encoding="utf-8"
        # if you write without converting ti json it will give error
    )


def load__jobs(path):
    try:
        target = Path(path)
        text = target.read_text(encoding="utf-8")
        return json.loads(text)
    except FileNotFoundError:
        print(f"File not found: {target}")
        return []
    except json.JSONDecodeError:
        print(f"Invalid JSON in {target}")
        return []


def is_ai_job(title):
    ai_keywords = {"ai", "ml", "llm"}
    for word in title.lower().split():
        if word in ai_keywords:
            return True
    return False


class JobTracker:
    def __init__(self):
        self.jobs = []

    def add(self, job):
        self.jobs.append(job)

    def ai_jobs(self):
        return [job for job in self.jobs if is_ai_job(job["title"])]


# self.salary makes the value part of the object, so it stays after the method ends.
# A plain salaries is scratch paper. It disappears when the method ends.



    def average_salary(self):
        if not self.jobs:
            return 0.0
        salary = [job["salary"] for job in self.jobs]
        avg_salary = sum(salary) / len(self.jobs)
        return avg_salary

    # def save(self,path):
    #     file_path = Path(path)
    #     file_path.parent.mkdir(parents=True,exist_ok=True)
    #     json_text = json.dumps(self.jobs)
    #     file_path.write_text(json_text,encoding="utf-8")

    def save(self,path):
        path_save_jobs(self.jobs,path)


    def load(self,path):
    #    self.joblist = load__jobs(path)
    #    for job in self.joblist:
    #        self.jobs.append(job)
        self.jobs = load__jobs(path)


tracker = JobTracker()

for job in jobs:
    tracker.add(job)
print(len(tracker.jobs))
print(tracker.average_salary())
# tracker.load(f"{data_dir}/tracker_data/jobs.json")
# tracker.load(f"{data_dir}/tracker_data/jobs.json")
print("tracker jobs",len(tracker.jobs))

tracker.save(f"{data_dir}/tracker_data/jobs.json")
print(Path(f"{data_dir}/tracker_data/jobs.json").exists())


t2 = JobTracker()
print(len(t2.jobs))  # 0, it starts empty
t2.load(f"{data_dir}/tracker_data/jobs.json")
print(len(t2.jobs))  # 5
print(t2.average_salary())  # 76000.0

t3 = JobTracker()
t3.load("day_03/nope.json")
print(t3.jobs)


