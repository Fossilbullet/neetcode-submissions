class Solution:
    def climbStairs(self, n: int) -> int:
        one = 1
        two = 1
        curr = 1

        #if(n==1):
        #    return 1;

        for i in range(n-1, 0, -1):
            curr = one + two
            temp = one
            one = curr
            two = temp
        
        return curr;
