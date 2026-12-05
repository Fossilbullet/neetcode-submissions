class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        string1hash = {}
        string2hash = {}

        for i in s1:
            string1hash[i] = string1hash.get(i, 0) + 1
        
        i = 0
        j = i+len(s1)-1
        print(string1hash)
        for x in s2[i:j+1]:
            string2hash[x] = string2hash.get(x, 0) + 1
            if x not in string1hash:
                string1hash[x] = 0
        
        while(j < len(s2)):
            print(string2hash.items())
            if string2hash.items() == string1hash.items():
                return True
            else:
                string2hash[s2[i]] -= 1
                i += 1
                j += 1
                if(j >= len(s2)):
                    break
                string2hash[s2[j]] = string2hash.get(s2[j], 0) + 1
                if s2[j] not in string1hash:
                    string1hash[s2[j]] = 0

        return False

        