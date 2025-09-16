from dto.request import OperationRequest

class Calculator:
    def soma(n1:int, n2:int):
        return n1 + n2
    def subtracao(n1:int, n2:int):
        return n1-n2
    
    def multiplicacao(n1:int, n2:int):
        return n1 * n2
    
    def divisao(n1:int, n2:int):
        if(n2 != 0):
            return n1 / n2
        else:
            return {"message": "Não é possível dividir por zero."}
    
    #def calculate(self, op: Operation):
    #    return op.operationName()