class MinStack:

    def __init__(self):
        self.minStack = []
        self.minElementArray = []


    def push(self, val: int) -> None:
        self.minStack.append(val)
        currMinElement = val
        if(len(self.minElementArray) > 0):
            currMinElement = min(val, self.minElementArray[len(self.minElementArray)-1])
        self.minElementArray.append(currMinElement)

    def pop(self) -> None:
        self.minStack.pop()
        self.minElementArray.pop()
        

    def top(self) -> int:
        return self.minStack[len(self.minStack)-1]

    def getMin(self) -> int:
        return self.minElementArray[len(self.minElementArray)-1]
