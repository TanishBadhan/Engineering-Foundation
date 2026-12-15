from fastapi import FastAPI, Path, Query, HTTPException
import json
from pydantic import BaseModel, Field, computed_field
from fastapi.responses import JSONResponse
from typing import Annotated, Literal, Optional
from pathlib import Path as FilePath         

DATA_FILE = FilePath(__file__).resolve().parent / "patients.json"
app = FastAPI()

GenderType = Literal["male", "female", "others"]

class Patient(BaseModel):
    
    id : str = Field(..., max_length=10, description= "Enter ID of the patient", examples=["P001"])
    name : str = Field(...,max_length=50, description="Enter Patient's name", examples=["John Doe"])
    city : str = Field(..., max_length=30, description="Enter the city of the patient", examples=["Chandigarh"])
    age : int = Field(..., gt=0, lt=120, description="Enter the current age of the patient") 
    gender: Annotated[GenderType, Field(..., description="Enter the patient's Gender", examples=["Male","Female","Others"])]
    height : float = Field(..., gt=0, description="Enter the height of the patient in meters")
    weight : float = Field(..., gt=0, description="Enter the weight of the patient in kilograms")
    
    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2), 2)
        return bmi 
    
    @computed_field
    @property
    def verdict (self)-> str:
        
        if self.bmi < 18.5:
            return "Underweight"
        
        elif self.bmi < 25:
            return "Normal"
        
        elif self.bmi < 30:
            return"overweight"
        else:
            return"Obese"
            
class Patient_Update(BaseModel):
        name : Annotated[Optional[str], Field(default=None, max_length=50)]
        city :  Annotated[Optional[str], Field(default=None, max_length=50)]
        age :  Annotated[Optional[int], Field(default=None, gt=0, lt=120)]
        height :  Annotated[Optional[float], Field(default=None, gt=0)]
        weight :  Annotated[Optional[float], Field(default=None, gt=0)]
        
def load_data():
    print("reading_from:", DATA_FILE)
    with open(DATA_FILE, "r") as file:
        data = json.load(file)
        
    return data 

def save_data(data):
    print(f"Saving {len(data)} patients to: {DATA_FILE}")

    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)
        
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
def view_patient(patient_id: str = Path(..., description="Enter the patient ID",examples="P001")):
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


@app.post("/create")
def create_patient(patient:Patient): # the user will send all the details of the patient which we are storing in the variable called <patient> and the data type should be our pydantic model<Patient> this ensures validation correctly
    
    # loading the existing data 
    data = load_data()
    
    # checking if the patient already exists in the DB
    if patient.id in data :
        raise HTTPException(status_code=400, detail="Patient already exists")
    
    # if not we will add the patient to the DB , the patient we are receiving is a <pydantic_object> from the user and what we need is a <python_dict> in the variable <data>.
    data[patient.id] = patient.model_dump(exclude={"id"})
    
    #save into json file 
    save_data(data)
    
    return JSONResponse(status_code=201, content={"message":"Patient Created Successfully"})

@app.put("/edit/{patient_id}")
def update_patient(patient_id: str, patient_update: Patient_Update):
    
    data = load_data()
    
    if patient_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found")
    
    existing_patient_info = data[patient_id]
    
    
    updated_patient_info = patient_update.model_dump(exclude_unset=True) # <exclude_unset=True> to get the values which the client has send to update
    
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value # the key and value given by the client is extracted and then the same key is found in the existing data of the patient and then the values are updated. 
        
    # existing_patient_info -> pydantic object -> updated bmi + verdict 
    existing_patient_info["id"] = patient_id 
    patient_pydantic_object = Patient(**existing_patient_info) # directly a pydantic object cant be created from exisiting_patient_info because the id is not present so in the exitinf patient info we set the id and then we can make the pydantic object 
    # -> pydantic object -> dict
    
    updated_patient_info = patient_pydantic_object.model_dump(exclude ={"id"})
     
    data[patient_id] = updated_patient_info
      
    # save data 
    save_data(data)
    
    return JSONResponse(status_code=202, content= "The data has been updated")

@app.delete("/delete/{patient_id}")
def delete_patient(patient_id : str):
    
    # load data 
     data = load_data()
     
     if patient_id not in data:
         raise HTTPException(status_code = 404 , detail = "Patient id not found")
     
     del data[patient_id]
     
     save_data(data)
     
     return JSONResponse(status_code=200, content="Patient has been deleted successfully" )