from pydantic import BaseModel,EmailStr,model_validator
from typing import List,Dict

class Patient(BaseModel):
    name:str
    age:int
    weight:float
    height:float
    allergies:List[str]
    contact_details:Dict[str,str]

    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency' not in self.contact_details:
            raise ValueError('Patient Older than 60 must have emergency contact')
        return self
def update_patient_details(patient:Patient):
    print(patient.name)
    print(patient.age)
    print(patient.contact_details['phone'])
    print(True if 'emergency' in patient.contact_details else False)

patient_info={'name':'keshav','height':180.5,'age':70,'weight':75.2,'allergies':['pollen','dust'],'contact_details':{'emergency':'yuhu','phone':'9891629112'}}
patient1=Patient(**patient_info)
update_patient_details(patient1)
