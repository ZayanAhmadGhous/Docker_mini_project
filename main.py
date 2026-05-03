from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import pickle
import numpy as np

app = FastAPI()

# Input schema
class ValidateData(BaseModel):
    age: int
    hours: int
    exp: int

# Load model once
with open("model/salary_model.pkl", "rb") as file:
    model = pickle.load(file)

@app.get("/")
def greet():
    return {"message": "Hello, User!"}


@app.post("/predict")
def predict(data: ValidateData):
    try:
        input_data = np.array([[data.age, data.hours, data.exp]])
        prediction = model.predict(input_data)[0]

        return {
            "status": "success",
            "input": data.dict(),
            "prediction": float(prediction)
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))