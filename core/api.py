from django.http import HttpResponse
from ninja import NinjaAPI,Schema
from typing  import Optional
import os

from aicop.crew import aicop as EngineeringTeam

api=NinjaAPI()


class RunRequest(Schema):
    requirements: str
    module_name: str = "accounts.py"
    class_name: str = "Account"


class RunResponse(Schema):
    result: str




@api.post("/run", response=RunResponse)
def run(request, payload: RunRequest):
    # Ensure output dir exists since your tasks write to output/{module_name}
    os.makedirs("output", exist_ok=True)
    inputs = payload.dict()
    result = EngineeringTeam().crew().kickoff(inputs=inputs)
    return {"result": str(result)}