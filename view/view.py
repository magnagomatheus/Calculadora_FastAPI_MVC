class View:

    def response(result:int):
        if(result == None):
            return {"message": "It was not possible to calculate this operation."}
        return {"message": f"The result is {result}"}

    