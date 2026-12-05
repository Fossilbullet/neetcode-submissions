class Solution:
    def countBits(self, n: int) -> List[int]:
        dp = [0]
        offset = 1

        for i in range(1, n+1):
            if(i == 2*offset):
                dp.append(1)
                offset = i
            else:
                dp.append((1 + dp[i-offset]))

        return dp

            