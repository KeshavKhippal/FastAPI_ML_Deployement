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
    gender: str
    age: int
    address: Address       # Use corrected Address class
    weight: float # kg
    height: float # meter
    allergies: List[str]
    contact_details: Dict[str, str]


def update_patient_details(patient: Patient):
    print(patient.name)
    print(patient.age)
    print("Height in meter:", patient.height)
    print("pincode", patient.address.pincode)
    print(patient.contact_details['phone'])
    print(True if 'emergency' in patient.contact_details else False)


address_info = {
    'house_no': 123,
    'street': 'MG Road',
    'city': 'Bangalore',
    'state': 'Karnataka',
    'pincode': 560001
}
address1 = Address(**address_info)  # Use corrected Address class


patient_info = {
    'name': 'keshav',
    'gender': 'male',  # Added missing gender field
    'height': 1.805,
    'age': 70,
    'weight': 75.2,
    'allergies': ['pollen', 'dust'],
    'contact_details': {'emergency': 'yuhu', 'phone': '9891629112'},
    'address': address1
}
patient1 = Patient(**patient_info)
update_patient_details(patient1)

