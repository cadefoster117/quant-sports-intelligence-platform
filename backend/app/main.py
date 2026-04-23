from fastapi import FastAPI
from api import router

app = FastAPI(title="Quant Enterprise v2")

app.include_router(router)

@app.get("/")
def root():
    return {"status": "quant enterprise v2 online"}