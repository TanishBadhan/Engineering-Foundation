# when the validation depends on multiple fields of the model, then we use the model_validator.

# In our scenario we want that if the age of the patient is gt 60 then in the contacts there should be a n emergency contact number. If and only if it is present we create the patient else we dont create one.

from pydantic import BaseModel, EmailStr, model_validator


class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    contact_details: dict[str,str]

#-----no method is defined as we are working on the whole model itself------
    @model_validator(mode='after')
    def validate_emergency_contact(cls,model):
        if model.age>=60 and "emergency_contact" not in model.contact_details :
            raise ValueError("Emergency contacts are compulsory for the patients aged more than 60years.")
        return model

def update_patient_data(patient:Patient):
    print(f"Name:{patient.name}")
    print(f"Age: {patient.age}")
    print(f"Weight: {patient.weight}")
    print(f"Email:{patient.email}")
    if patient.age>=60:
        print(f"Emergency contact:{patient.contact_details['emergency_contact']}")
        print("Patient data updated successfully.")
    else:
        print("Patient data updated successfully.")

patient_info = {"name":"Tanish Badhan", "age":0, "github_URL":"https://githubcom/TanishBadhan","email":"tanish@gmail.com","weight":70.5,"contact_details":{"phone":"123-456-7890","emergency_contact":"123-456-7890"}}

patient1 = Patient(**patient_info) # validation is done here --> also type coersion.

update_patient_data(patient1)