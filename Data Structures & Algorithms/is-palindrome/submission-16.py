class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1

        while(i < j):
            while not s[i].isalnum():
                if i < j:
                    i += 1
                else:
                    return True
            while not s[j].isalnum():
                if i < j:
                    j -= 1
                else:
                    return True

            if s[i].lower() != s[j].lower():
                return False
            else:
                i += 1
                j -= 1
        
        return True
        