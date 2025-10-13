from pydantic import BaseModel,EmailStr,computed_field
from typing import List,Dict

class Patient(BaseModel):
    name:str
    age:int
    weight:float #kg
    height:float #meter
    allergies:List[str]
    contact_details:Dict[str,str]

    @computed_field
    @property
    def calculated_bmi(self)->float:
        bmi=round(self.weight/(self.height**2),2)
        return bmi

def update_patient_details(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Height in meter:",patient.height)
    print("BMI value:",patient.calculated_bmi)
    print(patient.contact_details['phone'])
    print(True if 'emergency' in patient.contact_details else False)

patient_info={'name':'keshav','height':1.805,'age':70,'weight':75.2,'allergies':['pollen','dust'],'contact_details':{'emergency':'yuhu','phone':'9891629112'}}
patient1=Patient(**patient_info)
update_patient_details(patient1)

