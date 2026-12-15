# In pydantic using one model as a field in the other model, that is known as the nested model.

# suppose in our application we need the user to enter the address, we may define it as <str> but from it to pull out the specific info we need will take a lot of time. So here Address is a complex kind of data that is formed from multiple more data. Here we purpose to make the Address itself as a model anmd then using that model inside the Patient class model as field. 
#------ Goal to achieve: making address as a model, then using the address model as a field inside the Patient model to get the desired results ------ 

from pydantic import BaseModel

class Address(BaseModel):
    city: str
    state: str 
    pin: str # we use the str type here because if we define it as <int> data type problem arises like if my PIN is 0071 pydantic and python will keep only 71 thinking 00 is of no use as the int data-type is used for doing arithemetic operations on, but here with PIN we dont do any operations at all and we always want to retain all the digits of it so we define the data-type as <str>.
    
class Patient(BaseModel):
    name: str 
    gender: str 
    age: int 
    address : Address

#  making the address_dict to be used to test it. 
address_dict= {"city":"Chandigarh","state":"Chandigarh","pin":"160032"}

# creating address1 pydantic object of the pydantic model
address1 = Address(**address_dict)

#patient dictonary
patient_dict = {"name":"Tanish Badhan","gender":"Male", "age":20, "address":address1}

# patient model's pydantic object 
patient1 = Patient(**patient_dict)


print(patient1.name)
print(patient1.age)
print(patient1.address.city)
print(patient1.address.pin)
# now using just the patient1 pydantic object that has the whole dict with the info of both the patient details and the dict of the address you can pull out any of the information you desire to easily. This is what makes the nested models so powerful allowing us to save time and even fulfill the application needs seamlessly. 

# Better organzation 

# readability 

# scalable and reusable