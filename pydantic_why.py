from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
    name: Annotated[str,Field(max_length=50, title="Name of the patient",description = "Give the name of the patient in less than 50 chars" , example=['Ajay','Vishal'])]  
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0,lt=120)
    weight: Annotated[float, Field(gt=0, strict = True)]
    married: Annotated[bool, Field(default=None, description="is the patient married or not")]
    allergies: Annotated[Optional[List[str]], Field(default=None, max_length =5)   ]
    contact_details: Dict[str, str]
    
    """
    why you use Dict[str, str] not dict because it only validate the it is dictionary or not , but not check what inside it . 
    But Dict[str, str] check that contact details must dictionary and their key and values must be string .
    
    two step validates
    """


def update_patient_data(patient: Patient):

    print(patient.name)
    print(patient.age)
    print(patient.allergies)
    print(patient.married)
    print('updated')

patient_info = {'name':'Hargovind', 'email':'Har@gmail.com', 'linkedin_url':'http://linkedin.com/1322', 'age': '30', 'weight': '75.2','contact_details':{'phone':'2353462'}}

patient1 = Patient(**patient_info)

update_patient_data(patient1)