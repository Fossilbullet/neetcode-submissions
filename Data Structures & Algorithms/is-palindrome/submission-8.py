class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0
        j = len(s)-1

        while(i < j):
            if((ord(s[i].lower()) < ord('a') or ord(s[i].lower()) > ord('z')) and (ord(s[i].lower()) < ord('0') or ord(s[i].lower()) > ord('9'))):
                i = i + 1
            elif((ord(s[j].lower()) < ord('a') or ord(s[j].lower()) > ord('z')) and (ord(s[j].lower()) < ord('0') or ord(s[j].lower()) > ord('9'))):
                j = j - 1
            else:
                if(s[i].lower() != s[j].lower()):
                    return False
                else:
                    i = i + 1
                    j = j - 1
        
        return True