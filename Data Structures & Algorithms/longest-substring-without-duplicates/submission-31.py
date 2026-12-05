class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        i = 0
        j = 0
        hashset = set()
        maxStringLen = 1

        while(j < len(s)):
            print("J is " + str(j))
            if s[j] in hashset:
                while s[i] != s[j] and i < j:
                    hashset.remove(s[i])
                    i = i + 1
                
                hashset.remove(s[i])
                i = i + 1

                hashset.add(s[i])
                hashset.add(s[j])
                print("Hashset 2 " + str(hashset))
            else:
                print("String Found is " + s[i:j+1])
                maxStringLen = max(maxStringLen, j-i+1)
                hashset.add(s[j])
            j += 1
        return maxStringLen