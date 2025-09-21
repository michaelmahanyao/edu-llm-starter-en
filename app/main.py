from fastapi import FastAPI

app = FastAPI(title="Edu LLM API (EN)", version="0.1.0")

@app.get("/v1/health")
def health():
    return {"status": "ok", "message": "English version running"}
