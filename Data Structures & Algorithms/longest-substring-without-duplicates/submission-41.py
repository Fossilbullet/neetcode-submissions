class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 1:
            return len(s)

        l = 0
        r = l + 1
        lettersinsubstring = set([s[l]])
        maxsubstringlen = 0
        
        while r < len(s):
            while s[r] in lettersinsubstring:
                lettersinsubstring.remove(s[l])
                l += 1
            
            lettersinsubstring.add(s[r])
            maxsubstringlen = max(maxsubstringlen, r-l+1)
            r += 1
        
        return maxsubstringlen