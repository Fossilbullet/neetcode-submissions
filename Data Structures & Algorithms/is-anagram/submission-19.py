class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if(len(s) != len(t)):
            return False
        

        hashmap1 = defaultdict(int)
        hashmap2 = defaultdict(int)

        for let in s:
            hashmap1[let] += 1
        
        for let in t:
            hashmap2[let] += 1
        

        return hashmap1 == hashmap2
