from pydantic import BaseModel
from typing import List, Dict

class Address(BaseModel):  # Fixed typo: Addresss -> Address
    house_no: int
    street: str
    city: str
    state: str
    pincode: int

class Patient(BaseModel):
    name: str
    gender: str='Male'
    age: int
    address: Address       # Use corrected Address class

address_dict={
    'house_no':123,
    'street':'MG Road',
    'city':'Bangalore',
    'state':'Karnataka',
    'pincode':560001
}
address1=Address(**address_dict)  # Use corrected Address class
patient_info = {
    'name': 'keshav',
      # Added missing gender field
    'age': 70,
    'address': address1
}
patient1 = Patient(**patient_info)
 

temp=patient1.model_dump(exclude={'name': True, 'age': True, 'address': {'state': True}})

temp1=patient1.model_dump(exclude_unset=True)
temp12=patient1.model_dump_json()
print(temp1)
print(type(temp))