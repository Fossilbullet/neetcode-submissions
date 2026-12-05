class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        if(len(temperatures) == 1):
            return [0]

        stack = [(temperatures[0], 0)]
        returnedarr = [0] * len(temperatures)

        for i in range(len(temperatures)):
            print(stack[len(stack)-1])
            topofstack = (stack[len(stack)-1])[0]
            if(len(stack) == 0):
                stack.append((temperatures[i], i))
            elif(temperatures[i] > topofstack):
                for j in range(len(stack)-1, -1, -1):
                    if((stack[j])[0] < temperatures[i]):
                        returnedarr[(stack[j])[1]] = i - ((stack[j])[1])
                        stack.pop()
                stack.append((temperatures[i], i))
            else:
                stack.append((temperatures[i], i))
        
        for k in range(len(stack)):
            returnedarr[((stack[k])[1])] = 0

        return returnedarr

