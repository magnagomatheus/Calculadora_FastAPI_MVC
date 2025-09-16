from pydantic import BaseModel

class OperationRequest(BaseModel):
    operationName: str
    n1: int
    n2: int