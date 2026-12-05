class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        if(len(position) == 1):
            return 1
        
        stack = []
        pairs = []
        
        for pos, spd in zip(position, speed):
            pairs.append([pos, spd])

        pairs.sort(reverse=True)
        print(pairs)

        for car in pairs:
            stack.append(car)
            if(len(stack) > 1):
                currcararrivaltime = (target-car[0]) / car[1]
                prevcararrivaltime = (target-stack[-2][0]) / stack[-2][1]
                if(currcararrivaltime <= prevcararrivaltime):
                    stack.pop()
        
        return len(stack)



        

        

