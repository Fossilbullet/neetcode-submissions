class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashmap = {}
        
        if(len(s) != len(t)):
            return False

        for i in range(0, len(s)):
            id1 = s[i]
            if(id1 in hashmap):
                hashmap[id1] = hashmap[id1] + 1
            else:
                hashmap[id1] = 1
        
        for j in range(0, len(t)):
            id2 = t[j]
            if(id2 in hashmap):
                hashmap[id2] = hashmap[id2] - 1
            else:
                hashmap[id2] = 1
        
        for key in hashmap:
            if(hashmap[key] != 0):
                return False
        
        return True