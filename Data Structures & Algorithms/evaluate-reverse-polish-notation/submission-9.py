class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        
        operationStack = []

        for token in tokens:
            if(token == "+" or token == "-" or token == "*" or token == "/"):
                secondelement = int(operationStack.pop())
                firstelement = int(operationStack.pop())

                if(token == "+"):
                    newelement = firstelement + secondelement
                elif(token == "-"):
                    newelement = firstelement - secondelement
                elif(token == "*"):
                    newelement = firstelement * secondelement
                else:
                    newelement = int(firstelement / secondelement)
                
                operationStack.append(str(newelement))

            else:
                operationStack.append(token)
        
        return int(operationStack.pop())