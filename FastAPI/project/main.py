from fastapi import FastAPI
import json

app = FastAPI()

def load_data():
    with open("patients.json", "r") as file:
        data = json.load(file)

    return data

@app.get("/")
def home():
    return {"message": "This is the home page of the patient management system."}

@app.get("/about")
def about():
    return {"message": "This is a fully functional patient management system built with FastAPI. Author: Tanish Badhan."}

@app.get("/view")
def view():
    data = load_data()
    return data

@app.get("patient/{id}")
def view_patient(id: str):
    data = load_data()
    for patient in data:
        if patient["id"]== id:
            return patient