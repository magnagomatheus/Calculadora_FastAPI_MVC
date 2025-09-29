from Dto.operation_request import OperationRequest
from Model.calculator import Calculator
from View.view import View

class OperationControl:

    def calculate(opRequest: OperationRequest):
        name = opRequest.opName.lower()
        result = None

        if(name == "sum"):
            result = Calculator.sum(opRequest.value1, opRequest.value2)
        elif(name == "subtraction"):
            result = Calculator.subtraction(opRequest.value1, opRequest.value2)
        elif(name == "multiplication"):
            result = Calculator.multiplication(opRequest.value1, opRequest.value2)
        elif (name == "division"):
            result = Calculator.division(opRequest.value1, opRequest.value2)
        print(f"r-->{result}")  
        return View.response(result)
