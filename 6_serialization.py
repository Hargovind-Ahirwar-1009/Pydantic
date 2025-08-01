from pydantic import BaseModel

class Address(BaseModel):
    city : str
    state: str
    pincode: str
    
  
class Patient(BaseModel):
    
    name: str
    gender: str
    age: int 
    address: Address
    
address_dict = {'city':'gurgaon' , 'state':'haryana','pincode':'122001'}

address1 = Address(**address_dict)

patient_dict = {'name': 'nitish', 'gender': 'male', 'age': 35, 'address': address1}

patient1 = Patient(**patient_dict)
 
temp = patient1.model_dump()
temp_json = patient1.model_dump_json()
temp_json = patient1.model_dump_json(include = ['name' , 'address']) # include function use to include parmeter(name , gender etc ) to the file  . it present same for model_dump()
temp_json = patient1.model_dump_json(exclude=['age']) # similar to include , exclude help us to not include the parmeter in file

print(temp)
print(type(temp))

print(temp_json)
print(type(temp_json))