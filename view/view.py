
class CalculatorView:
    def result(result: int):
        return {"message": f"The result is: {result}"}
    
    def badResult():
        return {"message": "It was not possible to calculate this operation."}