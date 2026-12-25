from fastapi import FastAPI

app = FastAPI(title="AEGIS CYBER AI")


@app.get("/api/health")
def health():
    return {"status": "ok"}
