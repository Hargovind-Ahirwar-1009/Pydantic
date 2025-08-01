from pydantic import BaseModel, EmailStr , AnyUrl, Field, field_validator
from typing import Optional, List , Dict, Annotated

class Patient(BaseModel):
    
    name: str
    email: EmailStr
    age: Annotated[int , Field(gt=0 , lt = 120)]
    weight: Annotated[float, Field(gt=0, strict = True)]
    married: Annotated[bool , Field(default=None , description = "Is patient is married or not")]
    allergies: Annotated[Optional[List[str]], Field(max_lenght = 3)]
    contact_details: Dict[str,str]
    
    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        
        valid_domain = ['hdfc.com' ,'icic.com']
        
        valid_email = value.split('@')[-1]
        
        if valid_email not in valid_domain:
            raise ValueError('Not a Valid mail domain')
        
        return value
    
    @field_validator('name')
    @classmethod
    def transform_name(cls, value):
        return value.upper()
    
    @field_validator('age' , mode = 'after')
    @classmethod
    def valid_age(cls, value):

        if 0 < value < 100:
            return value
        else:
            raise ValueError('Age should be in between 0 to 120')
        
def update_patient_data(patient: Patient):
    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')
 
 
patient_info = {'name':'Ajay', 'email':'abc@icic.com', 'age': '30', 'weight': 75.2, 'married': True, 'allergies': ['pollen', 'dust'], 'contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1) 
    