from fastapi import FastAPI, Path, Query, HTTPException
from pydantic import BaseModel, Field
from typing import Annotated, Literal
import json
from fastapi.responses import JSONResponse

app=FastAPI()

class patient(BaseModel):

    id : Annotated[str, Field(..., description="ID of the patient",examples=["P001"])]
    name: Annotated[str, Field(..., description="Name of the patient", examples=["Rahul"])]
    age: Annotated[int, Field(..., gt=0, lt=120, description="Age of the patient")]
    gender: Annotated[Literal["male","female","others"], Field(..., description="Gender of the patient" )]
    city: Annotated[str, Field(..., description="City of the patient where he located")]
    issue: Annotated[str, Field(..., description="what is the issue of patient")]
    height: Annotated[float, Field(..., gt=0, description="The height if the patient")]
    weight: Annotated[float, Field(...,gt=0,  description="The weight of the patient")]   

@app.get("/load_data")

def load_data():
    with open ("patients.json","r") as f:
        data=json.load(f)
    return data

def save_data(data):
    with open("patients.json","w") as f:
        json.dump(data, f)

@app.post("/create")

def create_patient(name:patient):

    data=load_data()

    if name.id in data:
        raise HTTPException(status_code=400, detail="Patient ID already exist")
    
    data[name.id]=name.model_dump(exclude=['id'])
    
    save_data(data)

    return JSONResponse(status_code=200, content={"message":"patient created successfully"})

    


