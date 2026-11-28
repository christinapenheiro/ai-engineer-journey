from pathlib import Path
import json
import csv
import os
from dotenv import load_dotenv


load_dotenv()  # reads .env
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


# my first python to json conversion and write a python dict as a json file format
#


# A. Save and load JSON
# written with - (with open + json.dump)
def save__jobs(jobs,path):
    target = Path(path)
    with open(target,"w",encoding="utf-8") as file:
        content = json.dump(jobs,file,indent=2)
    # print(content) here print doesn't work because json.dump() returns None: It writes straight to the file and does not return the serialized JSON string, so content is None and print(content) prints None. Use json.dumps(jobs, indent=2) if you want a string in memory.


save__jobs(jobs,"jobs.json")

# write file (with pathlib + json.dumps)

def path_save_jobs(jobs,path):
    target = Path(path)
    # Multiple nested folders: Path(path) creates every missing folder in the chain because parents=True is set.
    target.parent.mkdir(parents=True,exist_ok=True)
    target.write_text(
        # json.dumps(...) produces the JSON text string, and target.write_text(..., encoding="utf-8") handles opening, writing, and closing the file in one call.
        json.dumps(jobs,indent=4),encoding="utf-8"
        # "{bad",encoding="utf-8"
        # if you write without converting ti json it will give error
    )


path_save_jobs(jobs,Path("./day_03/saved_by_path/jobs.json"))


# load jobs (using pathlib + json.loads)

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


jobs_data = load__jobs("./day_03/saved_by_path/jobs.json")
# print(type(jobs_data))
# print(jobs_data)

# print(jobs_data == jobs) #True


# B. Handle errors without crashing
# created a bad file format
path_save_jobs("{bad", f"{data_dir}/broken.json")

# handling a missing path data/nope.json and bad file format

missing_data = load__jobs(f"{data_dir}/nope.json")
broken_data = load__jobs(f"{data_dir}/broken.json")
print(missing_data)
print(broken_data)


# C. Export and import CSV

def export_csv(jobs,path):
    file_path = Path(path)
    file_path.parent.mkdir(parents=True,exist_ok=True)
    with open(file_path,"w",newline="",encoding="utf-8") as file:
        field_name = ["title","company","salary","remote","skills"]
        writer = csv.DictWriter(file,fieldnames=field_name)
        writer.writeheader()
        writer.writerows(jobs)


def convert_csv(jobs):
    new_list = []
    for job in jobs:
        new_dict = {}
        new_dict["title"] = job.get("title","")
        new_dict["company"] = job.get("company","")
        new_dict["salary"] = job.get("salary","")
        new_dict["remote"] = job.get("remote","")
        new_dict["skills"] = ";".join(job.get("skills",""))
        new_list.append(new_dict)
    # print(new_list)
    return new_list


to_csv_data = convert_csv(jobs)
export_csv(to_csv_data,f"{data_dir}/jobs.csv")


def import_csv(path): #imported csv as how it was, list created from string
    new_list = []
    file_path = Path(path)
    with open (file_path,"r",newline="",encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for job in reader:
            new_dict = {}
            new_dict["title"] = job.get("title","")
            new_dict["company"] = job.get("company","")
            new_dict["salary"] = int(job.get("salary",""))
            new_dict["remote"] = bool(job.get("remote",""))
            new_dict["skills"] = job.get("skills","").split(";")
            new_list.append(new_dict)
        return new_list


loaded = import_csv(f"{data_dir}/jobs.csv")
print(loaded[0]["salary"])
print(type(loaded[0]["salary"]))
