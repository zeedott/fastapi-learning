import fastapi as fastapi
import json

app = fastapi.FastAPI()
with open("patients.json", "r") as f:
    patients_data = json.load(f)


#  END POINTS OF API
@app.get("/")
def hello():
    return { "message": "Hello World", "status": "success" }

@app.get("/patients")
def get_patients():
    return patients_data

@app.get("/patients/id/{patient_id}")
def get_patient_by_id(patient_id: str):

    for patient in patients_data:
        if patient["id"] == patient_id:
            return patient

    return {"msg":" Patient NOT found"}    


@app.get("/patients/name/{patient_name}")
def get_patient_by_name(patient_name: str):

    for patient in patients_data:
        if patient["name"] == patient_name:
            return patient

    return {"msg":" Patient NOT found "}    

@app.get("/patients/age/{patient_age}")
def get_patient_by_age(patient_age: int):

    for patient in patients_data:
        if patient["age"] == patient_age:
            return patient

    return {"msg":" Patient NOT found "}
