class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if(len(s) == 0):
            return 0
        
        string = set(s)
        maxLength = 1

        for letter in string:
            currLength = 1
            l = 0
            r = l + 1
            frequencies = defaultdict(int)
            frequencies[s[l]] = 1

            while(r < len(s)):
                frequencies[s[r]] = frequencies[s[r]] + 1
                currLength = currLength + 1

                while((r-l+1) - frequencies[letter] > k):
                    frequencies[s[l]] = frequencies[s[l]] - 1
                    l = l + 1
                    currLength = currLength - 1
                
                maxLength = max(currLength, maxLength)
                r = r + 1
        
        return maxLength

