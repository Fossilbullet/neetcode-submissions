class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        if(len(s) == 0):
            return 0
        
        maxLength = 1
        string = set(s)


        for character in string:
            currLength = 1
            frequencies = defaultdict(int)
            frequencies[s[0]] = 1

            l = 0
            r = l + 1

            while(r < len(s)):
                frequencies[s[r]] = frequencies[s[r]] + 1
                print(character)
                print((r-l+1), frequencies[character])
                print(l, r)
                print()
                currLength = currLength + 1
                while((r-l+1) - frequencies[character] > k):
                    frequencies[s[l]] = frequencies[s[l]] - 1
                    currLength = currLength - 1
                    l = l + 1

                print(currLength)
                maxLength = max(maxLength, currLength)
                r = r + 1
    
        return maxLength

