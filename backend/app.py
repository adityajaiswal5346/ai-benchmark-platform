from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from database import SessionLocal, engine
from models.report_model import BenchmarkReport
from sqlalchemy.orm import Session
from database import Base

from models.router import get_model_name
from models.model_client import generate_text
from benchmark.metrics import measure_latency, get_ram_usage

app = FastAPI()
Base.metadata.create_all(bind=engine)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Request schema
class PromptRequest(BaseModel):
    model: str
    prompt: str

@app.get("/")
def home():
    return {"message": "LLM Benchmark API running 🚀"}

@app.post("/generate")
def generate(req: PromptRequest):

    model_name = get_model_name(req.model)

    def run():
        return generate_text(model_name, req.prompt)

    response, latency = measure_latency(run)

    ram = get_ram_usage()
    result, latency = measure_latency(run)

    response = result[0]

    # SAVE TO DATABASE
    db = SessionLocal()

    report = BenchmarkReport(
        model=model_name,
        prompt=req.prompt,
        latency=latency,
        ram_used=ram,
        response=response
    )

    db.add(report)

    db.commit()

    db.close()

    return {
        "model": model_name,
        "response": response,
        "latency": latency,
        "ram_used": ram
    }

@app.get("/reports")
def get_reports():

    db = SessionLocal()

    reports = db.query(BenchmarkReport).all()

    db.close()

    return reports