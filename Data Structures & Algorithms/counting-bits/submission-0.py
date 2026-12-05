class Solution:
    def countBits(self, n: int) -> List[int]:
        output = []
        for i in range(0, n+1):
            count = 0
            binarynum = int(bin(i)[2:], 2)
            print(binarynum)
            while(binarynum != 0):
                if((binarynum & 1) != 0):
                    count = count + 1
                binarynum = binarynum >> 1
            output.append(count)

        return output