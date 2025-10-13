from fastapi import FastAPI,Path,HTTPException,Query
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

#query parameter to sort patient -sortby(wt,ht,bmi) and order-(ascend /descend)
@app.get("/sort")
def sort_patient(sort_by:str=Query(...,description='Sort on the basis of height,weighta or bmi'),order:str=Query('asc')):   #ascendin hamara default value hai, ... measn required param, w/o it meaning option
    valid_fields=['height','bmi','weight']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400,detail=f"Invalid field select from {valid_fields}")
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400,detail="Invalid order request")
    
    data=load_Data()
    sort_order=True if order=='desc' else False
    sorted_data=sorted(data.values(), key=lambda x: x.get(sort_by,0),reverse=sort_order)

    return sorted_data

# create endpoints
