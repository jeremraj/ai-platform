from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello AI"}

@app.get("/animals")
def all_animals():
    return{tuple(["Lion", "Tiger","Cheetah","Black Panther"])}
