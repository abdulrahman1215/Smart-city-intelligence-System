from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "FastAPI Service Running"}

@app.get("/crowd-analysis")
def crowd_analysis():
    density = random.randint(0, 100)

    if density < 30:
        status = "Safe"
    elif density < 70:
        status = "Moderate"
    else:
        status = "Danger"

    return {
        "density": density,
        "status": status
    }