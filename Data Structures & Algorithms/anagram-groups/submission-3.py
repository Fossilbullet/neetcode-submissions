class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmaps = []
        returnedlist = []
        usedindices = []
        for string in strs:
            hashm = {}
            for letter in string:
                if(letter in hashm):
                    hashm[letter] = hashm[letter] + 1
                else:
                    hashm[letter] = 1
            hashmaps.append(hashm)
        
        for i in range(0, len(hashmaps)):
            comparinghash = hashmaps[i]
            anagrams = [strs[i]]
            if(i in usedindices):
                continue
            usedindices.append(i)
            for j in range(i+1, len(hashmaps)):
                if((comparinghash == hashmaps[j]) and (j not in usedindices)):
                    anagrams.append(strs[j])
                    usedindices.append(j)
            
            returnedlist.append(anagrams)
        
        return returnedlist



