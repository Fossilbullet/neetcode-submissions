class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        string1hashmap = {}
        string2hashmap = {}

        for i in s1:
            string1hashmap[i] = string1hashmap.get(i, 0) + 1
        
        i = 0
        j = i + len(s1)-1

        for x in s2[i:j+1]:
            string2hashmap[x] = string2hashmap.get(x, 0) + 1
            if x not in string1hashmap:
                string1hashmap[x] = 0
        
        while j < len(s2):
            if string1hashmap == string2hashmap:
                return True
            else:
                string2hashmap[s2[i]] -= 1
                i += 1
                j += 1
                if j >= len(s2):
                    break
                string2hashmap[s2[j]] = string2hashmap.get(s2[j], 0) + 1
                if s2[j] not in string1hashmap:
                    string1hashmap[s2[j]] = 0

        return False