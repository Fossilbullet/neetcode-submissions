class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = l+1
        maxsubstringlength = 0
        currlength = 1

        if(len(s) == 0):
            return 0
        
        if(len(s) == 1):
            return 1

        hashset = set(s[0])

        while(r < len(s)):
            if(s[r] not in hashset):
                hashset.add(s[r])
                currlength = currlength + 1
                print(hashset)
                print(currlength)
            else:
                while(s[r] in hashset):
                    print(hashset)
                    print(currlength)
                    hashset.remove(s[l])
                    l = l + 1
                    currlength = currlength - 1
                
                hashset.add(s[r])
                currlength = currlength + 1
            
            maxsubstringlength = max(maxsubstringlength, currlength)
            r = r + 1
    
        return maxsubstringlength

