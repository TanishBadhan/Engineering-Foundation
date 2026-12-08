# when you have to subjectively do data validation according to the client or your business.

from pydantic import BaseModel, EmailStr, field_validator


class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: int 
    weight: float
    contact_details: dict[str,str]
    
    @field_validator('email')
    @classmethod
    def validate_email(cls, value):
        
        valid_domains = ["gmail.com", "yahoo.com", "outlook.com"]
        
        domain_name = value.split("@")[-1]
        
        if domain_name not in valid_domains:
            raise ValueError("not a valdid domain")
        return value
        
        
def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.email)
    print("Patient data updated successfully.")
     
patient_info = {"name":"Tanish Badhan", "age":20, "github_URL":"https://githubcom/TanishBadhan","email":"tanish@gmail.com","weight":70.5,"contact_details":{"phone":"123-456-7890"}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)