from fastapi import FastAPI , HTTPException
import json

app = FastAPI()

@app.get('/')
def greet():
    return {"message" : "WELCOME TO HOME PAGE"} 


@app.get('/hello')
def hello():
    return {"message" : "hello"}


# helper function
def load_data():
    with open("students.json","r") as file:
        return json.load(file)


@app.get('/student')
def student():
    return load_data()


@app.get("/student/{student_id}")
def get_id(student_id:str):
    data = load_data()
    if student_id not in data :
        raise HTTPException(status_code=404, detail="Student not found")
 
    return data[student_id]
 