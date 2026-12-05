class Solution:
    def reverseBits(self, n: int) -> int:
        accum = 0
        for i in range(0, 32):
           bit = ((n >> i) & 1) == 1
           accum = accum + (bit << (31-i))
        
        return accum