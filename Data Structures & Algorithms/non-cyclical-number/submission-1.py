class Solution:
    def isHappy(self, n: int) -> bool:
        ranset = set()

        while(n != 1):
            if(n in ranset):
                return False
            else:
                ranset.add(n)
            suml = 0
            while(n % 10 != 0 or n/10 != 0):
                print(n)
                suml = suml + ((n%10)**2)
                if(n <= 9):
                    n = int(n/10)
                    suml = suml + (n**2)
                else:
                    n = int(n/10)
            n = suml
        
        return True