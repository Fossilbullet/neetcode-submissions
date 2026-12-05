class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        string = set(s)

        if(len(s) == 0):
            return 0

        maxLength = 1

        for letter in string:
            l = 0
            r = l+1
            currLength = 1
            frequencies = defaultdict(int)
            frequencies[s[0]] = frequencies[s[0]] + 1
            while(r < len(s)):
                frequencies[s[r]] = frequencies[s[r]] + 1
                currLength = currLength + 1
                while((r-l+1)-(frequencies[letter]) > k):
                    print("letter")
                    print(letter)
                    print((r-l), frequencies[letter])
                    print("indices")
                    print(l, r)
                    frequencies[s[l]] = frequencies[s[l]] - 1
                    l = l + 1
                    currLength = currLength - 1

                maxLength = max(maxLength, currLength)
                r = r + 1

        return maxLength