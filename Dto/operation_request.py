from pydantic import BaseModel

class OperationRequest(BaseModel):
    opName:str
    value1:int
    value2:int