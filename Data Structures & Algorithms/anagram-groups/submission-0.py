class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        dicts = []
        groupings = []
        for string in strs:
            tempdict = dict()
            for let in string:
                if let in tempdict:
                    tempdict[let] = tempdict[let] + 1
                else:
                    tempdict[let] = 1
            dicts.append(tempdict)
        
        anagramsets = []
        foundanagrams = []
        for idx1 in range(0, len(dicts)):
            if idx1 not in foundanagrams:
                foundanagrams.append(idx1)
                anagrams = [strs[idx1]]
                for idx2 in range(idx1+1, len(dicts)):
                    if dicts[idx1] == dicts[idx2] and idx2 not in foundanagrams:
                        anagrams.append(strs[idx2])
                        foundanagrams.append(idx2)
                anagramsets.append(anagrams)
        
        return anagramsets

