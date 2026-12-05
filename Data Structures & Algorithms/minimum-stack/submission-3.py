class MinStack:

    def __init__(self):
        self.minStack = []
        self.minElement = []

    def push(self, val: int) -> None:
        self.minStack.append(val)
        if(len(self.minElement) > 0):
            minimumElement = min(self.minElement[len(self.minElement)-1], val)
        else:
            minimumElement = val
        self.minElement.append(minimumElement)

    def pop(self) -> None:
        self.minStack.pop()
        self.minElement.pop()

    def top(self) -> int:
        return self.minStack[len(self.minStack)-1]

    def getMin(self) -> int:
        return self.minElement[len(self.minElement)-1]
        
