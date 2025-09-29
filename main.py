from typing import Union

from enum import Enum

from fastapi import FastAPI

from Control.operation_control import OperationControl
from Dto.operation_request import OperationRequest

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}


#@app.get("/sum/{value1}/{value2}")
#def sum(value1:int, value2:int):
#    return value1 + value2


# Making predefined parameters using ENUM
#class Operations(str, Enum):
#    sum = "sum"
##    subtraction = "sub"
#    multiplication = "mult"
#    division = "div"

#@app.get("/{operation_name}")
#async def get_operation(operation_name: Operations):
#    if operation_name is Operations.sum:
#        return {"Operation": operation_name, "message": "Sum operation will be process"}
#    elif operation_name.value == "sub":
#        return {"Operation": operation_name, "message": "Subtraction operation will be process"}
# #   elif operation_name is Operations.multiplication:
 #       return {"Operation": operation_name, "message": "Multiplication operation will be process"}
 #   elif operation_name is Operations.multiplication:
   #     return {"Operation": operation_name, "message": "Division operation will be process"}


@app.post("/operation")
async def calculate(opRequest: OperationRequest):
    return OperationControl.calculate(opRequest)