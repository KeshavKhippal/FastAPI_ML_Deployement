from pydantic import BaseModel,EmailStr,Field,field_validator
from typing import List,Dict

class Patient(BaseModel):
    name:str
    age:int
    #to check if the email is of ICICI/HDFC employee
    email:EmailStr
    weight:float
    allergies:List[str]
    contact_details:Dict[str,str]

    #s1:meed tp create a fn with a decorator
    @field_validator('email')
    @classmethod #tells its a class mthod
    def email_validation(cls,value):#input class, and email value
        valid_domains=['hdfc.com','icici.com']
        #ex=abc@gmail.com
        domain_name=value.split("@")[-1] #  a string which contains last part of list split by @ ['abc','gmail.com'], so we get domain_name='gmail.com'

        if domain_name not in valid_domains:
            raise ValueError('Not a valid domain')
        
        return value
    @field_validator('name')
    @classmethod 
    def transform_name(cls,value):
        return value.upper() 
patient_info={'name':'keshav','age':30,'weight':75.2,'email':"kkhippal@icici.com",'allergies':['pollen','dust'],'contact_details':{'phone':'9891629112'}}


patient1=Patient(**patient_info) #validation, type-corsion
def insert_patient_data(patient:Patient):
    print(patient.name)
    print(patient.age)
    print("Inserted into DATA")
insert_patient_data(patient1)
