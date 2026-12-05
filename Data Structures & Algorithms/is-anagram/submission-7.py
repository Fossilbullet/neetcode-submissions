class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        string1 = dict()
        string2 = dict()
        for let1 in s:
            if let1 in string1:
                string1[let1] = string1[let1] + 1
            else:
                string1[let1] = 1
        for let2 in t:
            if let2 in string2:
                string2[let2] = string2[let2] + 1
            else:
                string2[let2] = 1
    
        if string1 == string2:
            return True;
        else:
            return False;