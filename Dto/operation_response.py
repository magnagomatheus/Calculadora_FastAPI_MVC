class OperationResponse:

    def setResponse(result:int):
        if(result == 0):
            return {"message": f"Was not possible to do this operation."}    
        return result