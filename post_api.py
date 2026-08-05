import fastapi
from fastapi import Body

app = fastapi.FastAPI()
@app.get("/")
def read_root():
    return {"message": "api is running..."}

@app.post("/items/")
def create_item(item: dict = Body(..., example={"id": "p007", "name": "Patient name", "age": 30, "gender": "male", "phone": "1234567890", "address": "123 Main St", "email": "patient@example.com", "blood_group": "O-"})):
    return {"item": item}   