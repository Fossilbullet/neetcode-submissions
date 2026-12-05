class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if(len(position) == 1):
            return 1

        pairs = []
        stack = []

        for position, speed in zip(position, speed):
            pairs.append([position, speed])
        
        pairs.sort(reverse=True)
        
        for car in pairs:
            stack.append(car)
            if(len(stack) > 1):
                currcarreachtime = (target-car[0]) / car[1]
                lastcarreachtime = (target-stack[-2][0]) / stack[-2][1]
                if(currcarreachtime <= lastcarreachtime):
                    stack.pop()

        return len(stack)


        

        

