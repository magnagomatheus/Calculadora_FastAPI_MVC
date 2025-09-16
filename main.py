from fastapi import FastAPI
from model.calculadora import Calculator
from dto.request import OperationRequest
from controller.controller import CalculatorController

app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/somar/{n1}/{n2}")
async def soma(n1:int, n2:int):
    calc = Calculator()
    resultado = calc.soma(n1, n2)
    return resultado

@app.post("/operation")
async def create_operation(operation:OperationRequest):
    return operation

@app.post("/calculate")
def calculate(operation: OperationRequest):
    return CalculatorController.calculate(operation)