# when you have to subjectively do data validation according to the client or your business.

from pydantic import BaseModel, EmailStr, field_validator


class Patient(BaseModel):

    name: str
    email: EmailStr
    age: int
    weight: float
    contact_details: dict[str,str]

#------- field validator for the email ---------
    @field_validator('email') # this validation is set to the regards to the very personal validators of a company yoou want to setup for.
    @classmethod
    def validate_email(cls, value):

        valid_domains = ["gmail.com", "yahoo.com", "outlook.com"]

        domain_name = value.split("@")[-1]

        if domain_name not in valid_domains:
            raise ValueError("not a valdid domain")
        return value

#------- field validator for the name ---------
    @field_validator('name')
    @classmethod
    def name_transform(cls,value):
        return value.upper()

#------- field validator for the age ---------
    @field_validator('age') # you can use mode = before / after too in there which decides the type coersion when exactly you want to validate the data. for eg: if keep mode=before then if the age is in "30" str the field validator wont validate it as the pydantic was not able to convert it to the int which it does. but if mode = after ( which is default mode ) then first if you entered the age as "30" the str willbe converted to int by pydantic and then there would be no error in the terminal at all.
    @classmethod
    def validate_age(cls,value):
        if 18<value<70:
            return value
        else:
            raise ValueError("You don't have the appropriate age to use this application")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.weight)
    print(patient.email)
    print("Patient data updated successfully.")

patient_info = {"name":"Tanish Badhan", "age":20, "github_URL":"https://githubcom/TanishBadhan","email":"tanish@gmail.com","weight":70.5,"contact_details":{"phone":"123-456-7890"}}

patient1 = Patient(**patient_info) # validation is done here --> also type coersion.

update_patient_data(patient1)