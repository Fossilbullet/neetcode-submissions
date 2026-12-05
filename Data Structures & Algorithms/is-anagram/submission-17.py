class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        string1hm = {}
        string2hm = {}

        if(len(s) != len(t)):
            return False
        
        for i in range(0, len(t)):
            if(s[i] in string1hm):
                string1hm[s[i]] = string1hm[s[i]] + 1
            else:
                string1hm[s[i]] = 0
            
            if(t[i] in string2hm):
                string2hm[t[i]] = string2hm[t[i]] + 1
            else:
                string2hm[t[i]] = 0
            
        return (string1hm == string2hm)