from fastapi import FastAPI,Path,HTTPException
import json
app=FastAPI()

def load_Data(): #helper fn to open json file using json module
    with open('patients.json','r') as f:
        data=json.load(f)
    return data
@app.get('/')
def landingWelcome():
    return {'message':'Paitent management system API'}

@app.get('/about')
def aboutPage():
    return {'message: A filly functional API to manage your patient records '}


@app.get('/view')
def view():
    data=load_Data()
    return data

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str=Path(...,description='ID of the patient in DB',example="P001")):
    #load all patients
    data=load_Data()
    if(patient_id in data):
        return data[patient_id]
  
        # return {'error':"patient not found"}
    #problem witht his code is that if person not found , it returns error but HTTP code is 200 which is wring
    #hence we need to fix it and use HTTPException
    raise HTTPException(status_code=404,detail="Patient Not found")