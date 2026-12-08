# Through this we can export our pydantic model objects as <python_dict> or <JSON>.
# pydantic gives us build in methods using which we can export into <python_dict> or <JSON>.

from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str
    pin: str

class Patient(BaseModel):
    name: str
    gender: str
    age: int
    address : Address

address_dict= {"city":"Chandigarh","state":"Chandigarh","pin":"160032"}
address1 = Address(**address_dict)

patient_dict = {"name":"Tanish Badhan","gender":"Male", "age":20, "address":address1}
patient1 = Patient(**patient_dict)

temp = patient1.model_dump()# converts existing <pydantic model object> to <python_dict>
temp1 = patient1.model_dump_json()
print(temp)
print(temp1)