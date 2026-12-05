class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        i = 0
        j = 0
        maxSubstringLen = 1
        hashset = set()

        while j < len(s):
            if s[j] in hashset:
                while s[i] != s[j] and i < j:
                    hashset.remove(s[i])
                    i = i + 1
                
                hashset.remove(s[i])
                i += 1
                hashset.add(s[j])
            
            else:
                hashset.add(s[j])
                print(hashset)
                maxSubstringLen = max(maxSubstringLen, j-i+1)
            
            j += 1
        
        return maxSubstringLen


        