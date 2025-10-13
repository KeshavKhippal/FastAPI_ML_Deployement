# def insert_patient_data(name,age):
#     print(name)
#     print(age)
#     print("Inserted into DATA")
# insert_patient_data("harsh","sixty-nine")
# senior programmer expecting that age would be int type, but junior sent string type

# implementing pydantic logic

# building pydantic schem
from pydantic import BaseModel,Field,AnyUrl,EmailStr
from typing import List,Dict,Annotated,Optional

class Patient(BaseModel):
    # STEP1: defining schema (type validation)
    name:str
    age:int
    email:EmailStr
    weight:Annotated[float,Field(gt=0,strict=True)] # strict doesnt allow to conv str to int for check which pydantic already smartly does
     
    married:Annotated[bool,Field(default=None,description="Are you married?")]
    allergies:Annotated[Optional[List[str]],Field(default=None,max_length=5)] # why nots written list- it validates only if the data sent is a list , but not every item in list is string
    contact_details:Dict[str,str]


#step4 we have sent a pydantic object named Patient, whose type is similar of class Patient, hence fn will be executed
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted into DATA")

def update_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted into DATA")

# creating pydantic obj
patient_info={'name':'keshav','age':'30','weight':75.2,'married':True,'allergies':['pollen','dust'],'contact_details':{'phone':'9891629112'}}

patient1=Patient(**patient_info)

# this data rules will be applied, then we eill get this obj(step2)
#step3 send obj to function
insert_patient_data(patient1)
