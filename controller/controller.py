from model.calculadora import Calculator
from view.view import CalculatorView
from dto.request import OperationRequest

class CalculatorController:

    def calculate(op: OperationRequest):
        if(op.operationName == "soma"):
            result = Calculator.soma(op.n1, op.n2)
        elif(op.operationName == "subtracao"):
            result = Calculator.subtracao(op.n1, op.n2)
        elif(op.operationName == "multiplicacao"):
            result = Calculator.multiplicacao(op.n1, op.n2)
        elif(op.operationName == "divisao"):
            result = Calculator.divisao(op.n1, op.n2)
        else:
            return CalculatorView.badResult()

        return CalculatorView.result(result)