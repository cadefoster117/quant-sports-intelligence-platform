from fastapi import APIRouter
from model import predict
from analyst import generate_report

router = APIRouter()

@router.get("/analyze")
def analyze(match: str):
    pred = predict(match)
    report = generate_report(match, pred)
    return {"match": match, "prediction": pred, "report": report}