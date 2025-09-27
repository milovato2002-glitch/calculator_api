# 4_calculator.py
# A simple calculator with add and subtract functions

from fastapi import FastAPI
import uvicorn
from pydantic import BaseModel, Field

app = FastAPI(
    title="Calculator API",
    description="A simple calculator API with add and subtract operations",
    version="0.2.0",
)

class CalculationInput(BaseModel):
    a: float = Field(..., description="First number")
    b: float = Field(..., description="Second number")

class CalculationResult(BaseModel):
    operation: str
    a: float
    b: float
    result: float

@app.post("/add", response_model=CalculationResult)
def add(calculation: CalculationInput):
    res = calculation.a + calculation.b
    return CalculationResult(operation="add", a=calculation.a, b=calculation.b, result=res)

@app.post("/subtract", response_model=CalculationResult)
def subtract(calculation: CalculationInput):
    res = calculation.a - calculation.b
    return CalculationResult(operation="subtract", a=calculation.a, b=calculation.b, result=res)

@app.get("/")
def read_root():
    return {"message": "Calculator API is running. Use /add or /subtract endpoints."}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=9321)
