class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxSubstringLen = 0
        frequencies = {}
        maxfrequency = 0

        for r in range(len(s)):
            frequencies[s[r]] = frequencies.get(s[r], 0) + 1
            maxfrequency = max(maxfrequency, frequencies[s[r]])


            while((r-l+1)-maxfrequency > k):
                frequencies[s[l]] -= 1
                l = l + 1
            
            maxSubstringLen = max(maxSubstringLen, (r-l+1))
        
        return maxSubstringLen
            
        