from fastapi import FastAPI, Path, Query, HTTPException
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

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str = Path(..., description="Enter the patient ID",example="P001")):
    #load all the patients data 
    data = load_data()

    if patient_id in data:
            return data[patient_id]    
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description="Sort on the basis of weight, height or BMI"), order: str = Query("low-high", description="Sort in (low-high or high-low ) order")):
    
    valid_fields = ["height", "weight", "bmi"]
    valid_orders = ["low-high", "high-low"]
    
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail="Invalid sort field entered.Choose from weight, height or bmi.")
    
    if order not in valid_orders:
        raise HTTPException(status_code=400, detail="Invalid order entered. Use 'low-high' or 'high-low'.")
    
    data = load_data()
    
    sort_order = True if order=="high-low" else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse= sort_order)
    
    return sorted_data