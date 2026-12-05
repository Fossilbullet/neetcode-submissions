class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashm1 = {}
        hashm2 = {}

        for let1 in s:
            if let1 in hashm1:
                hashm1[let1] += 1
            else:
                hashm1[let1] = 1
        
        for let2 in t:
            if let2 in hashm2:
                hashm2[let2] += 1
            else:
                hashm2[let2] = 1

        return hashm1 == hashm2