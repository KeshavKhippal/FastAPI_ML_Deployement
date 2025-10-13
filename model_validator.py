from pydantic import BaseModel,EmailStr
from typing import List,Dict

class Partient(BaseModel):
    name:str
    age:int
    weight:float
    allergies:List[str]
    contact_details:Dict[str]