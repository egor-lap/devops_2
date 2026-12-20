from fastapi import FastAPI

app = FastAPI(title="FastAPI DevOps Service")


@app.get("/")
def read_root():
    return {"message": "Service is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
