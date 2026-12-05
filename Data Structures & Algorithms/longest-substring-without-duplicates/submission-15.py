class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = l+1

        if(len(s) == 0):
            return 0
        
        maxLength = 1
        currLength = 1
        hashset = set(s[0])

        while(r < len(s)):
            if(s[r] not in hashset):
                currLength = currLength + 1
                hashset.add(s[r])
            else:
                while(s[r] in hashset):
                    hashset.remove(s[l])
                    l = l + 1
                    currLength = currLength - 1
                hashset.add(s[r])
                currLength = currLength + 1
            
            maxLength = max(maxLength, currLength)
            r = r + 1
        
        return maxLength


        