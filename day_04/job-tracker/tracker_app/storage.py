from pathlib import Path
import json
from typing import List
from models import Job
from pydantic import ValidationError


def save__jobs(jobs:List[{Job}], path):
    target = Path(path)
    target.parent.mkdir(parents=True,exist_ok=True)
    job_list = [job.model_dump() for job in jobs]
    with open(target, "w", encoding="utf-8") as file:
        json.dump(job_list, file, indent=2)

# save__jobs([job.model_dump() for job in job_all],Path("./day_04/job-tracker/info/info.json"))


def load__jobs(path) -> List[Job]:
    try:
        target = Path(path)
        text = target.read_text(encoding="utf-8")
        rows = json.loads(text)
        jobs = []
        for row in rows:
            try:
                job = Job(**row)
                jobs.append(job)
            except ValidationError:
                print(f"Skipping bad row: {row}")
                return []
        return jobs
    except FileNotFoundError:
        print(f"File not found: {target}")
        return []
    except json.JSONDecodeError:
        print(f"Invalid JSON in {target}")
        return []


print(load__jobs("./day_04/job-tracker/info/info.json"))
