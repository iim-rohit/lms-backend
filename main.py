from fastapi import FastAPI

app = FastAPI(
    title="LMS Prolect",
    description="learning management system backend",
    version="1.0.0",
)


@app.get("/")
def root():
    return {"message": "welcome to LMS api"}


@app.get("/")
def health_check():
    return {"message": "backend is healthy"}