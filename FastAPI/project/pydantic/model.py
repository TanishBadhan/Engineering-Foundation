from pydantic import BaseModel, EmailStr, AnyUrl, Field, field_validator
from typing import Optional, Annotated

class Patient(BaseModel):
    name: str = Field(...,max_length=50, description="Enter the patient's name",json_schema_extra={"example": "John Doe"})
    email: EmailStr = Field(...,max_length=150, description="Enter the patient's email address",json_schema_extra={"example": "username123@gmail.com"})
    github_URL: Optional[AnyUrl] = Field(default= None, description="Enter the patient's GitHub URL",json_schema_extra={"example": "https://github.com/TanishBadhan"})
    age: int = Field(...,gt=18, lt=70)
    weight : float = Field(...,gt=0)
    married : Optional[bool] = Field(default=False)
    allergies : Optional[list[str]] = Field(default=None, max_length=10)
    contact_details: dict[str, str]
    
def insert_patient_data(patient: Patient):
     print(f"Name:{patient.name}")
     print(f"Age:{patient.age}")
     print(f"Allergies:{patient.allergies}")
     print(f"Married:{patient.married}")
     print("Patient data inserted successfully.")
     
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print("Patient data updated successfully.")
     
patient_info = {"name":"Tanish Badhan", "age":20, "github_URL":"https://githubcom/TanishBadhan","email":"tanish@example.com","weight":70.5,"contact_details":{"phone":"123-456-7890"}}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)

