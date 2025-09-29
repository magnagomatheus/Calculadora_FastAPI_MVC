
class Calculator:

    def sum(value1:int, value2:int):
        return value1 + value2
    
    def subtraction(value1:int, value2:int):
        return value1 - value2

    def multiplication(value1:int, value2:int):
        return value1 * value2

    def division(value1:int, value2:int):
        if(value2 != 0):
            return value1 / value2
        else:
            print(f"Not possible to divide by zero!")