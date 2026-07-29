from fastapi import FastAPI

app = FastAPI()

@app.get("/api/v1/")
def read_root() -> dict:
    return {"message": "Hello AI"}

@app.get("/api/v1/animals")
def all_animals():
    return{tuple(["Lion", "Tiger","Cheetah","Black Panther"])}
