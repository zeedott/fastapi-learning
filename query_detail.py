from fastapi import Query, HTTPException
import fastapi
import json
app = fastapi.FastAPI()

with open("patients.json", "r") as f:
    patient_data = json.load(f)

@app.get("/patients")
def get_patients(

    gender: str = Query(...)
):
    # Filter patients by gender
    filtered_patients = []
    for patient in patient_data:
        if patient["gender"] == gender:
            filtered_patients.append(patient) 
    
    if filtered_patients:
        return filtered_patients
    raise HTTPException(
        status_code=404,
        detail="No patients found"
    )

def get_patients_by_age_range(
    min_age: int = Query(..., description="Minimum age of the patients to retrieve"),
    max_age: int = Query(..., description="Maximum age of the patients to retrieve")
):
    # Filter patients by age range
    filtered_patients = []
    for patient in patient_data:
        if min_age <= patient["age"] <= max_age:
            filtered_patients.append(patient)
    
    if filtered_patients:
        return filtered_patients
    raise HTTPException(
        status_code=404,
        detail="No patients found"
    )    