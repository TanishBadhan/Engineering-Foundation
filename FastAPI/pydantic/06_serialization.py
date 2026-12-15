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
temp1 = patient1.model_dump_json()#exports as JSON 

temp2= patient1.model_dump(include=['name'])
#01.) here in the dict method we can control which all fields to views by using , <include=['field_name']>
#02.) and to exclude some we use <(exclude=["fields"])>
#03.) suppose the <gender was set as default to "Male"> so if i use <(exclude_unset= true)> all the keys that werent set by the user will not be registered at all even though a default parameter is there.

print(temp)
print(temp1)

# the only difference between json and python dict is that python recieves the <json> as <str> and <python_dict> as <dict>