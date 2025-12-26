from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"app": "app3 running"}
