class Solution:
    def isPalindrome(self, s: str) -> bool:
        i = 0;
        j = len(s)-1;
        while(i < j):  
            if(s[i].lower() != s[j].lower() and s[i].isalnum() == True and s[j].isalnum() == True):
                return False;
            if(s[i].isalnum() == True and s[j].isalnum() == True):
                i = i + 1
                j = j - 1
            if(s[i].isalnum() == False and s[j].isalnum() == False):
                i = i + 1
                j = j - 1
            if(s[i].isalnum() == True and s[j].isalnum() == False):
                j = j - 1
            if(s[i].isalnum() == False and s[j].isalnum() == True):
                i = i + 1
        
        return True;
            