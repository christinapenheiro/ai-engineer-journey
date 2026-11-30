from pydantic import BaseModel,ValidationError
from typing import List


class Job(BaseModel):
    title: str
    company: str
    salary: int
    remote: bool
    skills: List[str]


# job = Job(**jobs[0]) #used ** to unpack dict, otherwise there is TypeError
# print(job.salary)

# job_01 = Job(title="A", company="X", salary="95000", remote="False", skills=[])
# print(type(job_01.salary))
# print(type(job_01.remote))
# Pydantic converted the types from string to int and bool
# print(job_01)


# try:
#     job_02 = Job(title="A", company="X", salary="lots", remote=True)
#     print(job_02)
# except ValidationError as e:
#     # print([error["msg"] for error in e.errors()])
#     print(e)

# job_all = [Job(**job) for job in jobs]



