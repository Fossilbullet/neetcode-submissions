class Solution:
    def isHappy(self, n: int) -> bool:
        resset = set()

        while(n != 1):
            if(n in resset):
                return False;
            else:
                resset.add(n)
            
            sum=0
            while((n % 10 != 0) or (n/10 != 0)):
                sum = sum + ((n % 10)**2)
                if(n < 9):
                    n = int(n / 10)
                    sum = sum + (n**2)
                else:
                    n = int(n/10)
            n = sum
        
        return True;

                