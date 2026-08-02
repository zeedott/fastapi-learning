import fastapi as api
from fastapi import HTTPException, Path 
import json

app = api.FastAPI()
with open("patients.json", "r") as f:
    patient_data = json.load(f)


@app.get("/")
def hello():
    return { "message": "Hello, Patients Data loading...", "status": "success" }

@app.get("/view")
def view_patients():
    return patient_data

@app.get("/patients/id/{patient_id}")
def get_patient_by_id(patient_id: str = Path(description="The ID of the patient to retrieve")):
    for patint in patient_data:
        if patint["id"] == patient_id:
            return patint
    raise HTTPException(status_code=404, detail="Patient not found")


@app.get("/patients/name/{patient_name}")
def get_patient_by_name(patient_name: str = Path(description="The name of the patient to retrieve")):
    for patint in patient_data:
        if patint["name"] == patient_name:
            return patint
    raise HTTPException(status_code=404, detail="Patient not found")

@app.get("/patients/age/{patient_age}")
def get_patient_by_age(patient_age: int = Path(description="The age of the patient to retrieve")):
    matched_patients = []

    for patient in patient_data:
        if patient["age"] == patient_age:
            matched_patients.append(patient)

    if matched_patients:
        return matched_patients

    raise HTTPException(
    status_code=404,
    detail="No patients found"
    )

    