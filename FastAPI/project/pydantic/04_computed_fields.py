# computed fields are the the fields whose values are not provided by the user rather is calculated by us using the existing fields. Example: Age, Weight, Height for the calculation of BMI.

from pydantic import BaseModel, EmailStr, computed_field
class Patient(BaseModel):
    name: str
    email: EmailStr
    age: int
    height: float # mtr
    weight: float # kg
    contact_details: dict[str,str]

    @computed_field
    @property
    def calculate_bmi(self)-> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi


def update_patient_data(patient:Patient):
    print(f"\nName: {patient.name}")
    print(f"Age:  {patient.age}")
    print(f"Weight: {patient.weight}")
    print(f"Email: {patient.email}")
    print(f"BMI: {patient.calculate_bmi}")
    print("\nPatient data updated successfully.\n")

patient_info = {"name": "Tanish Badhan", "age":20, "github_URL":"https://githubcom/TanishBadhan","email":"tanish@gmail.com","weight":70.5,"height":1.67,"contact_details":{"phone":"123-456-7890"}}

Patient1= Patient(**patient_info)
update_patient_data(Patient1)